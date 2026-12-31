"""Prepare and verify a private per-build checklist. Does not contact any service."""
import argparse
import re
import hashlib
import json
import sys
from pathlib import Path
from branches import VERSION, inventory, loads, mapping

def build_plan(source, scope):
    if any(not s.strip() or '[' in s or ']' in s for s in scope):
        raise ValueError('Cần thông tin phạm vi đã điền đủ.')
    payload = source.read_bytes()
    data = inventory(loads(payload.decode('utf-8-sig')))
    rows = []
    for p in data['parameters']:
        for b in p['branches']:
            rows.append(dict(key=p['key'], condition=b['condition'], status='', evidence='',
                             reason='', routes=[]))
    return dict(version=VERSION, scope=scope, snapshot=hashlib.sha256(payload).hexdigest(),
                counts=data['counts'], warnings=data['warnings'], rows=rows)

def required(row, field):
    value = row.get(field)
    return isinstance(value, str) and value.strip().lower() not in ('','?','todo','tbd','...','n/a','-','unknown')

def validate(expected, report):
    mapping(report, 'Bản rà soát')
    for f in ('version','scope','snapshot','counts','warnings'):
        if expected[f] != report.get(f):
            raise ValueError('Không khớp ' + f + '. Đối chiếu đúng app, build và bản cấu hình trước khi tiếp tục.')
    items = report.get('rows')
    if not isinstance(items,list):
        raise ValueError('Thiếu danh sách rows.')
    if len(items)!=len(expected['rows']):
        raise ValueError('Thừa hoặc thiếu nhánh, bao gồm trường hợp thiếu Default.')
    issues = []
    for i,(want,got) in enumerate(zip(expected['rows'],items),1):
        mapping(got,'Nhánh')
        if any(k not in got or want[k]!=got[k] for k in ('key','condition')):
            raise ValueError('Sai khóa, thứ tự hoặc điều kiện ở dòng ' + str(i))
        def flag(msg):
            issues.append(str(i)+' • '+msg)
        if not required(got,'evidence'):
            flag('thiếu căn cứ')
        status = got.get('status')
        if status == 'unresolved':
            flag('chưa xác minh')
        elif status in ('inactive','shadowed','out_of_scope','no_ui','local_only'):
            if not required(got,'reason'):
                flag('thiếu lý do loại hoặc ghi chú')
            if got.get('routes'):
                flag('nhánh loại trừ có đường chạy')
        elif status == 'mapped':
            routes = got.get('routes')
            if not isinstance(routes,list) or not routes:
                flag('thiếu đường đi')
                continue
            for route in routes:
                mapping(route,'Đường đi')
                typ = route.get('type')
                if typ not in ('iap','reward','interstitial','direct','ui','resume','native'):
                    flag('thiếu loại hoặc loại chưa hỗ trợ')
                    continue
                needs = ['from','ref','next','proof']
                if typ == 'iap':
                    needs += ['purchased','dismissed','failure']
                if typ == 'reward':
                    needs += ['earned','notEarned','failure']
                if typ == 'interstitial':
                    needs += ['closed','failure']
                if typ in ('iap','reward'):
                    end = route.get('purchased' if typ=='iap' else 'earned')
                    if isinstance(end,str) and end.lower().strip(' .!') in (
                        'mua thành công','xem hết','xem hết reward','đã nhận thưởng',
                        'nhận thưởng','success','purchased','earned','reward','iap','pass'):
                        flag('chưa có đích sau khi mua hoặc nhận thưởng')
                absent = [n for n in needs if not required(route,n)]
                if absent:
                    flag('thiếu ' + ', '.join(absent))
        else:
            flag('chưa phân loại')
    return issues

def watch_build():
    """Consume xcodebuild output from stdin. Report the first actionable error immediately."""
    failed=False
    success=False
    marker=re.compile(r'(?:^|\s)(?:fatal )?error: |^ld: (?!warning:)|^Undefined symbols for architecture|^\*\* BUILD FAILED \*\*|xcodebuild: error:')
    for line in sys.stdin:
        text=line.strip()
        if not failed and marker.search(text) and not text.startswith(('//','|')) and not re.match(r'^\d+\s*\|',text):
            failed=True
            print('BUILD_ERROR · Báo ngay cho người dùng, kiểm tra log riêng và thử preview cách ly.',flush=True)
        success=success or '** BUILD SUCCEEDED **' in line
    if failed or not success:
        print('BUILD_INCOMPLETE · chưa xác nhận build thành công.',flush=True)
        return 1
    print('BUILD_OK · kiểm tra ảnh đầu tiên trước khi chụp hàng loạt.',flush=True)
    return 0

def main():
    if sys.argv[1:]==['--watch-build']:
        return watch_build()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot',type=Path)
    p.add_argument('--scope',nargs=6,required=True,metavar=('APP_ID','OS','ENV','PROJECT','BUILD','COMMIT'))
    options=p.add_mutually_exclusive_group(required=True)
    options.add_argument('--init',type=Path)
    options.add_argument('--check',type=Path)
    a=p.parse_args()
    try:
        expected=build_plan(a.snapshot,a.scope)
        print('Số biến, giá trị và Default',expected['counts'])
        if a.init:
            with a.init.open('x', encoding='utf-8') as file:
                json.dump(expected,file,ensure_ascii=False,indent=2)
            print('Đã tạo bản rà soát riêng tư. Số dòng',len(expected['rows']))
            return 0
        issues=validate(expected,loads(a.check.read_text(encoding='utf-8-sig')))
        warnings=expected['warnings']
        if warnings or issues:
            print('Cần rà lại. Cảnh báo nguồn',len(warnings),'• Lỗi hồ sơ',len(issues))
            for msg in issues[:15]:
                print(msg)
            return 1
        print('Đủ trường đối chiếu. Vẫn cần kiểm tra nội dung, ảnh và liên kết trên bản bàn giao.')
        return 0
    except (ValueError, OSError, RecursionError) as exc:
        p.error(str(exc))

if __name__=='__main__':
    sys.exit(main())
