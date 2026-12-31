"""Freeze a reviewed HTML and its assets in a new local directory. No network."""
import argparse
import base64
import hashlib
import json
import plistlib
import tempfile
from pathlib import Path
from branches import loads
from build_html import check, check_image_name, mime, validate, embed, image_status

def prepare(html, output, plist, icon, version):
    check(not output.exists(), 'Chọn thư mục tạm mới để giữ bản cũ.')
    check(html.suffix.lower()=='.html','Cần HTML đã dựng.')
    raw=html.read_bytes()
    text=raw.decode('utf-8')
    marker='<script id="workflow-data" type="application/json">'
    check(text.count(marker)==1,'Cần bản HTML có dữ liệu nhúng.')
    bundle=loads(text.split(marker,1)[1].split('</script>',1)[0])
    graph=bundle['report']
    status=image_status(graph)
    if status['missing'] or status['preview']:
        check(str(graph.get('previewNotice') or '').strip(),'Thiếu nhãn preview hoặc bản nháp. Dựng lại HTML.')
    check(not status['total'] or status['withImages'] or str(graph.get('draftReason') or '').strip(),'Thiếu toàn bộ ảnh, chưa ghi lý do bản nháp.')
    project=graph['project']
    for key in ['name','bundleId','branch','commit','updatedAt']:
        check(project.get(key),'Thiếu project.'+key)
    target=plistlib.loads(plist.read_bytes())
    check(target['BUNDLE_ID']==project['bundleId'] and target['PROJECT_ID'],'Sai plist Release.')
    rc=graph['remoteConfig']
    number=rc.get('templateVersion')
    if isinstance(number,dict):
        number=number.get('versionNumber')
    check(str(number or version).isdigit() and (not number or not version or str(number)==version),
          'Cần đúng phiên bản Remote Config.')
    icon_data=icon.read_bytes()
    check(mime(icon_data)=='png','Cần icon PNG.')
    validate(graph,rc['parameters'])
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        root=Path(temp)/'report'
        assets=root/'assets'
        assets.mkdir(parents=True)
        hashes={}
        def save(key, data):
            file=root/key
            file.parent.mkdir(exist_ok=True,parents=True)
            with file.open('xb') as f:
                f.write(data)
            hashes[key]=hashlib.sha256(data).hexdigest()
        save(html.name,raw)
        save('assets/workflow.json',(json.dumps(graph,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode())
        save('assets/app-icon.png',icon_data)
        for name,url in bundle['images'].items():
            check(name!='app-icon.png','Tên ảnh trùng icon app.')
            data=base64.b64decode(url.split(',',1)[1],validate=True)
            check_image_name(name,data)
            save('assets/'+name,data)
        check(embed(graph,rc['parameters'],assets.resolve())==bundle['images'],'Ảnh khác bản HTML.')
        meta=dict(schema=1,html=html.name,bundleId=project['bundleId'],firebase=target['PROJECT_ID'],
                  version=str(number or version),sha256=hashes)
        meta['images']=status
        meta['status']='draft' if status['missing'] or graph.get('draftReason') else ('preview' if status['preview'] else 'local')
        (assets/'review.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        root.rename(output)
    print(output/html.name,project['bundleId'],'RC v'+meta['version'],len(bundle['images']),'ảnh · chỉ lưu local')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('html',type=Path)
    cli.add_argument('output',type=Path)
    cli.add_argument('--plist',type=Path,required=True)
    cli.add_argument('--icon',type=Path,required=True)
    cli.add_argument('--version')
    try:
        prepare(**vars(cli.parse_args()))
    except (OSError,ValueError,KeyError,TypeError,AttributeError,IndexError,plistlib.InvalidFileException) as e:
        cli.error(str(e))
