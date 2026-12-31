"""Smoke test for the skill scripts, offline. Run from anywhere: python3 -B tests/selftest.py"""
import json
import plistlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]


def run(*args, ok=True):
    r = subprocess.run([sys.executable, '-B', *map(str, args)], cwd=SKILL, capture_output=True, text=True)
    assert (r.returncode == 0) == ok, f'{args} → {r.returncode}\n{r.stdout}{r.stderr}'


def save(path, graph):
    path.write_text(json.dumps(graph, ensure_ascii=False), encoding='utf-8')


with tempfile.TemporaryDirectory() as tmp:
    t = Path(tmp)
    # Demo round trip: extract → build → pack, readable image names kept.
    run('scripts/extract_html.py', 'assets/workflow.html', t / 'src')
    graph = json.loads((t / 'src/flow.json').read_text(encoding='utf-8'))
    first = graph['screens'][0]['image']
    assert not first.startswith('screens/img-'), first
    run('scripts/build_html.py', t / 'src/flow.json', t / 'demo.html')
    plist = t / 'Release.plist'
    plist.write_bytes(plistlib.dumps({'BUNDLE_ID': graph['project']['bundleId'], 'PROJECT_ID': 'demo'}))
    icon = t / 'src' / first

    # The RC version comes from templateVersion or --version, never from the app name.
    assert not graph['remoteConfig'].get('templateVersion')
    graph['app'] = graph['project']['name'] = 'Scanner v2'
    save(t / 'src/v2.json', graph)
    run('scripts/build_html.py', t / 'src/v2.json', t / 'v2.html')
    run('scripts/prepare_local.py', t / 'v2.html', t / 'pack', '--plist', plist, '--icon', icon, '--version', '123')
    assert json.loads((t / 'pack/assets/review.json').read_text(encoding='utf-8'))['version'] == '123'
    run('scripts/prepare_local.py', t / 'v2.html', t / 'pack2', '--plist', plist, '--icon', icon, ok=False)

    # Image names are checked at build time, not only when packing.
    (t / 'src/Màn (1).png').write_bytes(icon.read_bytes())
    graph['screens'][0]['image'] = 'Màn (1).png'
    save(t / 'src/bad.json', graph)
    run('scripts/build_html.py', t / 'src/bad.json', t / 'bad.html', ok=False)

# The installer ships every file the skill needs, and nothing else.
installer = (SKILL / 'remote-config-flow-map-installer.sh').read_text(encoding='utf-8')
listed = set(re.search(r'FILES=\((.*?)\)', installer, re.S)[1].split())
extra = {'remote-config-flow-map-installer.sh', 'MAINTAINING.md'}
actual = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob('*')
          if p.is_file() and p.name != '.DS_Store' and p.relative_to(SKILL).parts[0] != 'tests'} - extra
assert listed == actual, f'FILES khác thư mục skill: thiếu {actual - listed}, thừa {listed - actual}'
print('OK')
