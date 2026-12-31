"""Recover editable graph and embedded images from a workflow file without running its scripts."""
import argparse
import base64
import json
from pathlib import Path

from branches import loads
from build_html import check, check_image_name, mime

def extract(html, output):
    text = html.read_text(encoding='utf-8')
    marker = '<script id="workflow-data" type="application/json">'
    if marker in text:
        bundle = loads(text.split(marker, 1)[1].split('</script>', 1)[0])
        graph, images = bundle['report'], bundle['images']
    else:
        # Legacy canvas reports with JSON constants.
        decoder = json.JSONDecoder()
        graph = decoder.raw_decode(text.split('const REPORT=', 1)[1].lstrip())[0]
        images = decoder.raw_decode(text.split('const EMBEDDED_ASSETS=', 1)[1].lstrip())[0]
    check(isinstance(graph.get('screens'), list), 'Không nhận diện được sơ đồ.')
    output.mkdir()
    refs = list(graph['screens']) + list(graph.get('paywallPreviews', []))
    for s in graph['screens']:
        refs.extend(s.get('variants', []))
    for p in graph.get('remoteConfig', {}).get('parameters', {}).values():
        refs.extend(p['rows'])
    saved = {}
    for item in refs:
        ref = item.get('image')
        if not ref:
            continue
        if ref not in saved:
            url = images.get(ref, ref)
            check(url.startswith('data:image/') and ';base64,' in url, 'Thiếu ảnh nhúng.')
            data = base64.b64decode(url.split(',', 1)[1], validate=True)
            try:
                check_image_name(ref, data)
                name = ref  # keep readable names so rounds can be compared
            except ValueError:
                name = None
            used = {n.lower() for n in saved.values()}  # macOS disks ignore case
            n = len(saved)
            while name is None or name.lower() in used:
                n += 1
                name = 'screens/img-' + str(n) + '.' + mime(data)
            (output / name).parent.mkdir(parents=True, exist_ok=True)
            (output / name).write_bytes(data)
            saved[ref] = name
        item['image'] = saved[ref]
    (output/'flow.json').write_text(json.dumps(graph, ensure_ascii=False, indent=2), encoding='utf-8')
    print(output/'flow.json', '·', len(saved), 'ảnh')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    parser.add_argument('new_directory', type=Path)
    args = parser.parse_args()
    try:
        extract(args.html, args.new_directory)
    except (AttributeError, ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        parser.error(str(exc))
