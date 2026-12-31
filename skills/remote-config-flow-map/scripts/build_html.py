"""Build one portable workflow HTML from a graph, its screenshots and optional Firebase export."""
import argparse
import subprocess
import base64
import json
import re
from pathlib import Path

from branches import inventory, loads, mapping

TEMPLATE = Path(__file__).resolve().parents[1] / 'assets' / 'workflow.html'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return mapping(loads(path.read_text(encoding='utf-8-sig')), path.name)


def config_from(source):
    data = inventory(source)
    cfg = {k: data[k] for k in ('conditions', 'templateVersion', 'counts', 'warnings')}
    cfg['parameters'] = {}
    for spec in data['parameters']:
        key = spec['key']
        bucket = source if spec['group'] is None else source['parameterGroups'][spec['group']]
        param = bucket['parameters'][key]
        rows = []
        for branch in spec['branches']:
            name = branch['condition']
            row = {'group': name if name is not None else 'Default'}
            if branch.get('missing'):
                row.update(missing=True, status='Thiếu Default · kiểm tra trong app')
            elif branch.get('useInAppDefault'):
                row.update(value={'useInAppDefault': True}, status='Dùng mặc định của app')
            elif branch.get('dynamic'):
                value = param['defaultValue'] if name is None else param['conditionalValues'][name]
                row.update(value=value, status='Nguồn động · cần xác minh')
            else:
                row['value'] = branch.get('parsed', branch['raw'])
                if 'parsed' in branch:
                    row['raw'] = branch['raw']
                if branch.get('inferred'):
                    row['status'] = 'Giá trị xem trước · nguồn thiếu kiểu'
            if name in spec['unknownPriority']:
                row['status'] = 'Chưa rõ thứ tự ưu tiên'
            rows.append(row)
        cfg['parameters'][key] = dict(rows=rows, valueType=spec['valueType'], group=spec['group'])
    return cfg


def attach_config(graph, snapshot):
    cfg = graph.get('remoteConfig')
    if snapshot:
        check(cfg is None, 'Chỉ dùng một nguồn. Bỏ remoteConfig khỏi graph khi dùng --snapshot.')
        cfg = graph['remoteConfig'] = config_from(read(snapshot))
    check(isinstance(cfg, dict) and isinstance(cfg.get('parameters'), dict),
          'Cần --snapshot hoặc remoteConfig.parameters với các dòng rows.')
    params = cfg['parameters']
    for key, meta in mapping(graph.pop('configNotes', {}), 'configNotes').items():
        check(key in params, 'Không có biến ' + key)
        if 'note' in meta:
            params[key]['note'] = meta['note']
        for name, info in meta.get('groups', {}).items():
            rows = [r for r in params[key]['rows'] if r['group'] == name]
            check(len(rows) == 1, 'Không xác định được nhóm ' + key + ' / ' + name)
            check(set(info) <= {'id', 'status', 'image', 'flow'}, 'Chỉ bổ sung id, status, image, flow trong groups.')
            rows[0].update(info)
    for key, param in params.items():
        rows = mapping(param, key).get('rows')
        check(isinstance(rows, list) and rows, 'Thiếu rows cho ' + key)
        for row in rows:
            check(isinstance(row, dict) and row.get('group') and ('value' in row or row.get('missing')),
                  'Kiểm tra giá trị và nhóm của ' + key)
    return params


def validate(graph, params):
    screens = graph.get('screens')
    check(isinstance(screens, list) and screens, 'Thiếu screens.')
    ids = {}
    for screen in screens:
        sid = mapping(screen, 'Màn').get('id')
        check(isinstance(sid, str) and sid.strip() and sid not in ids, 'ID màn trống hoặc trùng.')
        variants = screen.get('variants', [])
        check(isinstance(variants, list), 'variants phải là mảng.')
        vids = [str(mapping(v, sid).get('id', i)) for i, v in enumerate(variants, 1)]
        check(len(vids) == len(set(vids)), 'Trùng biến thể ở ' + sid)
        ids[sid] = set(vids)
    if 'start' in graph:
        check(graph['start'] in ids, 'Không tìm thấy start.')
    edges = graph.get('transitions', [])
    if isinstance(edges, dict):
        check(all(isinstance(v, list) for v in edges.values()), 'Mỗi nguồn cần một mảng cạnh.')
        edges = [dict(mapping(t, 'Cạnh'), **{'from': sid}) for sid, ts in edges.items() for t in ts]
    check(isinstance(edges, list), 'transitions phải là mảng hoặc nhóm theo màn.')
    for edge in edges:
        a, b = mapping(edge, 'Cạnh').get('from'), edge.get('to')
        check(a in ids and b in ids, f'Cạnh không có màn tương ứng {a} → {b}')
        if 'variant' in edge:
            check(str(edge['variant']) in ids[b], 'Sai biến thể đích ' + b)
    indexed = {}
    for t in edges:
        if 'id' in t:
            eid = t['id']
            check(isinstance(eid, str) and eid.strip() and eid not in indexed, 'ID cạnh trống hoặc trùng.')
            indexed[eid] = t
    for key, spec in params.items():
        for row in spec['rows']:
            if 'flow' not in row:
                continue
            label = key + ' / ' + row['group']
            flow = mapping(row['flow'], label)
            if 'reason' in flow:
                check(set(flow) <= {'reason','note','paywallState'} and flow.get('paywallState','reference') == 'reference' and isinstance(flow['reason'], str) and flow['reason'].strip(),
                      'Cần nêu riêng lý do không có luồng cho ' + label)
                continue
            links = flow.get('edges')
            check(not row.get('missing') and set(flow) <= {'edges','variants','paths','note','paywallScreen','paywallState'} and
                  isinstance(links, list) and links and all(i in indexed for i in links)
                  and len(set(links)) == len(links), 'Kiểm tra các ID cạnh của ' + label)
            if 'paths' in flow:
                paths = flow['paths']
                check(isinstance(paths, list) and paths and all(isinstance(line, list) and line
                      and all(e in links for e in line) for line in paths)
                      and {e for line in paths for e in line} == set(links),
                      'Đối chiếu paths và edges cho ' + label)
                for line in paths:
                    check(all(indexed[a]['to'] == indexed[b]['from'] for a, b in zip(line, line[1:])),
                          'Đường đi bị ngắt trong ' + label)
            nodes = {indexed[i][end] for i in links for end in ('from', 'to')}
            check(flow.get('paywallState', 'reference') in ('reference', 'linked'),
                  'Kiểm tra trạng thái paywall ' + label)
            if flow.get('paywallState') == 'linked' or 'paywallScreen' in flow:
                check(flow.get('paywallScreen') in nodes, 'Màn paywall ngoài đường đi ' + label)
            choices = mapping(flow.get('variants', {}), label)
            check(all(n in nodes and str(v) in ids[n] for n, v in choices.items()),
                  'Biến thể ngoài luồng ' + label)
            check(all(n in choices for n in nodes if len(ids[n]) > 1), 'Thiếu biến thể của ' + label)
            for i in links:
                edge = indexed[i]
                dest = edge['to']
                if dest not in choices:
                    continue
                value = str(choices[dest])
                check(value == str(edge.get('variant', value)) and
                      value in map(str, edge.get('allowedVariants', [value])), 'Sai ảnh đích của ' + label)
    labels = mapping(graph.get('positionLabels', {}), 'positionLabels')
    check(all(k in params and k.startswith('position_show_') and isinstance(v, str)
              for k, v in labels.items()), 'Kiểm tra positionLabels.')
    for preview in graph.get('paywallPreviews', []):
        key = mapping(preview, 'paywallPreviews').get('key')
        matches = [r for r in params.get(key, {}).get('rows', [])
                   if r['group'] == preview.get('group') and not r.get('missing')]
        check(len(matches) == 1, 'Không xác định được giá trị nguồn của paywall.')
        value = matches[0]['value']
        if isinstance(value, str):
            value = loads(value)
        config = mapping(value, 'Cấu hình paywall')
        iap = mapping(config.get('iap', config), 'IAP')
        check(iap.get('iap_id'), 'Thiếu iap_id trong nguồn paywall.')
        prices = (iap.get('data') or {}).get('bundle_price') or iap.get('bundle_price') or {}
        for pid, product in mapping(preview.get('products', {}), 'products').items():
            check(pid in prices.get('id', []) and isinstance(product, dict),
                  'Product ID ngoài cấu hình paywall ' + pid)
    routes = graph.get('routes', [])
    check(isinstance(routes, list), 'routes phải là mảng.')
    for route in routes:
        steps = mapping(route, 'Nhánh').get('steps', [])
        check(all(i in ids for i in steps), 'Nhánh chứa ID màn không tồn tại.')
        for a, b in zip(steps, steps[1:]):
            check(any(t['from'] == a and t['to'] == b and
                      ('routes' not in t or route.get('id') in t['routes']) for t in edges),
                  f'Nhánh thiếu cạnh {a} → {b}')
    for item in screens + routes + edges:
        check(isinstance(item.get('keys', []), list) and all(k in params for k in item.get('keys', [])),
              'Danh sách keys có biến ngoài nguồn đã chọn.')
    if 'start' in graph:
        reached = {graph['start']}
        while True:
            more = {t['to'] for t in edges if t['from'] in reached} - reached
            if not more:
                break
            reached.update(more)
        skipped = [s for s in ids if s not in reached]
        if skipped:
            print('Cần đối chiếu các điểm vào riêng hoặc đường chưa nối từ start', ', '.join(skipped))
    return edges


def mime(data):
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        return 'png'
    if data.startswith(b'\xff\xd8\xff'):
        return 'jpeg'
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        return 'webp'
    if data[:6] in (b'GIF87a', b'GIF89a'):
        return 'gif'
    raise ValueError('Cần ảnh PNG, JPEG, WebP hoặc GIF hợp lệ.')


def check_image_name(name, data):
    # One rule for build, extract and pack: plain relative path, extension matches the bytes.
    check(all(re.fullmatch(r'[\w -][\w. -]*', part) for part in name.split('/'))
          and Path(name).suffix.lower()[1:].replace('jpg', 'jpeg') == mime(data),
          'Tên ảnh chỉ gồm chữ, số, khoảng trắng, dấu . - _ và đuôi đúng loại ảnh: ' + name)


def embed(graph, params, root):
    assets = {}
    items = list(graph['screens']) + list(graph.get('paywallPreviews', []))
    for screen in graph['screens']:
        items.extend(screen.get('variants', []))
    for param in params.values():
        items.extend(param['rows'])
    for item in items:
        name = item.get('image')
        if not name:
            continue
        check(isinstance(name, str), 'image phải là chuỗi.')
        if name.startswith('data:'):
            header, _, payload = name.partition(',')
            kind = mime(base64.b64decode(payload, validate=True))
            check(header == 'data:image/' + kind + ';base64', 'Sai định dạng data URI.')
            continue
        if name in assets:
            continue
        path = (root / name).resolve()
        check(path.is_relative_to(root) and path.is_file(), 'Ảnh thiếu hoặc ngoài thư mục nguồn ' + name)
        data = path.read_bytes()
        check_image_name(name, data)
        assets[name] = 'data:image/' + mime(data) + ';base64,' + base64.b64encode(data).decode('ascii')
    return assets


def read_project(repo, name):
    def git(*args):
        result = subprocess.run(['git', '-C', str(repo), *args], capture_output=True,
                                text=True, check=True)
        return result.stdout.strip()
    short, updated = git('log', '-1', '--format=%h %cI', '--abbrev=8').split()
    branch = git('branch', '--show-current') or 'Detached HEAD'
    return dict(name=name, branch=branch, commit=short, updatedAt=updated)


def image_status(graph):
    missing=[]
    previews=[]
    full=0
    for s in graph['screens']:
        if s.get('kind')=='result': continue
        for i,v in enumerate(s.get('variants') or [{}],1):
            key=s['id']+('/'+str(v.get('id',i)) if v else '')
            if not (v.get('image') or s.get('image')):
                missing.append(key)
            elif v.get('imageSource',s.get('imageSource')) in ('simulator-preview','mock','preview'):
                previews.append(key)
            else: full+=1
    count=full+len(previews)+len(missing)
    return dict(total=count,withImages=count-len(missing),preview=len(previews),missing=missing)

def prepare_display(graph,params):
    status=image_status(graph)
    missing=status['missing']
    removed=0
    for spec in params.values():
        for r in spec['rows']:
            flow=r.get('flow',{})
            lines=flow.get('paths',[])
            if not lines: continue
            unique=list(dict.fromkeys(tuple(line) for line in lines))
            removed+=len(lines)-len(unique)
            flow['paths']=[list(line) for line in unique]
    if removed: print('Gộp đường trùng hoàn toàn trong từng giá trị',removed,flush=True)
    if missing and not status['withImages']:
        check(str(graph.get('draftReason') or '').strip(),
              'Không có ảnh màn hình. Báo lỗi ngay, thử build cách ly hoặc preview. Chỉ xuất nháp nếu ghi draftReason.')
    if missing or status['preview'] or graph.get('draftReason'):
        print('CẢNH BÁO ·',status['withImages'],'/',status['total'],'trạng thái có ảnh · preview',status['preview'],'· thiếu',len(missing),flush=True)
        if not graph.get('previewNotice'):
            graph['previewNotice']='Bản nháp · %s/%s trạng thái có ảnh · %s preview mô phỏng. %s'%(status['withImages'],status['total'],status['preview'],graph.get('draftReason',''))
    return status


def build(flow, output, snapshot=None, repo=None, app_name=None, bundle_id=None):
    graph = read(flow)
    if repo:
        name = app_name or graph.get('project', {}).get('name') or graph.get('app') or repo.resolve().name
        project = read_project(repo, name)
        prior = graph.get('evidence', {}).get('commit')
        if prior and not (prior.startswith(project['commit']) or project['commit'].startswith(prior)):
            raise ValueError('Commit nguồn khác bằng chứng của báo cáo. Kiểm tra lại phạm vi.')
        graph['project'] = {**graph.get('project', {}), **project}
    elif app_name:
        graph.setdefault('project', {})['name'] = app_name
    if bundle_id is not None:
        graph.setdefault('project', {})['bundleId'] = bundle_id
    bundle_id = graph.get('project', {}).get('bundleId')
    if bundle_id:
        check(isinstance(bundle_id, str) and re.fullmatch(r'[a-zA-Z0-9_-]+(?:[.][a-zA-Z0-9_-]+)*', bundle_id),
              'Kiểm tra Bundle ID của app chính.')
    else:
        print('Thiếu Bundle ID, chỉ hiển thị thời điểm commit nếu có. Dùng --bundle-id hoặc project.bundleId.')
    if not all(graph.get('project', {}).get(k) for k in ('name','branch','commit')):
        print('Thiếu thông tin Git. Dùng --repo và --app-name hoặc bổ sung project vào graph.')
    params = attach_config(graph, snapshot)
    edges = validate(graph, params)
    coverage=prepare_display(graph,params)
    assets = embed(graph, params, flow.resolve().parent)
    html = TEMPLATE.read_text(encoding='utf-8')
    bundle = json.dumps(dict(report=graph, images=assets), ensure_ascii=False,
                        separators=(',', ':'), allow_nan=False).replace('<', r'\u003c')
    marker = '<script id="workflow-data" type="application/json">'
    check(html.count(marker) == 1, 'Mẫu HTML không đúng phiên bản.')
    left, tail = html.split(marker)
    html = left + marker + bundle + tail[tail.index('</script>'):]
    check(output.suffix.lower() == '.html', 'Tên đầu ra cần đuôi .html')
    with output.open('x', encoding='utf-8') as out:
        out.write(html)
    missing = coverage['missing']
    print(output, '·', len(graph['screens']), 'mục ·', len(edges), 'cạnh ·', len(params), 'biến ·',
          sum(not row.get('missing') for p in params.values() for row in p['rows']), 'giá trị')
    if missing:
        print('Chưa có ảnh', ', '.join(missing))
    for warning in graph['remoteConfig'].get('warnings', []):
        print(warning)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('graph', type=Path)
    cli.add_argument('output', type=Path)
    cli.add_argument('--snapshot', type=Path)
    cli.add_argument('--repo', type=Path, help='Thư mục Git của app đang được rà')
    cli.add_argument('--app-name', help='Tên app hiển thị')
    cli.add_argument('--bundle-id', help='Bundle ID của app chính đang rà')
    args = cli.parse_args()
    try:
        build(args.graph, args.output, args.snapshot, args.repo, args.app_name, args.bundle_id)
    except (subprocess.CalledProcessError, ValueError, TypeError, KeyError, AttributeError, OSError, RecursionError) as error:
        cli.error(str(error))
