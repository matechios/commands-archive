"""Read a client Firebase Remote Config export locally. Python 3.9+, standard library."""
import argparse
import json
import math
import sys
from pathlib import Path

VERSION = '4.2.2'


def unique(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("Trùng tên trường trong JSON. Kiểm tra bản xuất.")
        result[key] = value
    return result


def invalid_number(_):
    raise ValueError("Số không hợp lệ trong JSON.")


def loads(s):
    return json.loads(s, object_pairs_hook=unique, parse_constant=invalid_number)


def mapping(obj, label):
    if not isinstance(obj, dict):
        raise ValueError(label + ' phải là một đối tượng JSON.')
    return obj


def decode(value, kind, label, warnings):
    mapping(value, label)
    if len(value) != 1:
        raise ValueError(label + ' phải có đúng một nguồn giá trị.')
    if 'value' not in value:
        if value.get('useInAppDefault') is True:
            return {'useInAppDefault': True}
        source = next(iter(value))
        warnings.append(label + ' cần xác minh nguồn động hoặc định dạng chưa hỗ trợ.')
        return {'source': source, 'dynamic': True}
    raw = value['value']
    if not isinstance(raw, str):
        raise ValueError(label + ' cần chuỗi value của template Firebase. Kiểm tra định dạng xuất.')
    row = {'raw': raw}
    if kind == 'STRING':
        # Keep string IDs, textual booleans and zero padding intact.
        return row
    if kind == 'BOOLEAN':
        if raw.lower() not in ('true', 'false'):
            raise ValueError(label + ' không phải BOOLEAN hợp lệ.')
        row['parsed'] = raw.lower() == 'true'
    elif kind == 'NUMBER':
        try:
            n = float(raw)
            if not math.isfinite(n) or '_' in raw:
                raise ValueError
            row['parsed'] = int(raw) if raw.strip().lstrip('+-').isdigit() else n
        except (ValueError, OverflowError):
            raise ValueError(label + ' không phải NUMBER hữu hạn.')
    elif kind == 'JSON':
        try:
            row['parsed'] = loads(raw)
            json.dumps(row['parsed'], allow_nan=False)
        except (ValueError, OverflowError):
            raise ValueError(label + ' có JSON bên trong không hợp lệ hoặc trùng khóa.')
    elif kind is None:
        # Older exports may omit valueType. A parsed preview does not determine app semantics.
        try:
            parsed = loads(raw)
            json.dumps(parsed, allow_nan=False)
            row.update(parsed=parsed, inferred=True)
        except (ValueError, OverflowError):
            pass
    else:
        warnings.append(label + ' có valueType chưa hỗ trợ.')
    return row


def inventory(template, prefixes=()):
    mapping(template, 'Template')
    if 'parameters' not in template and 'parameterGroups' not in template:
        raise ValueError('Cần template Remote Config phía ứng dụng. Không dùng file cài đặt SDK.')
    warnings = []
    conditions = template.get('conditions', [])
    if not isinstance(conditions, list):
        raise ValueError('conditions phải là danh sách.')
    ranks = {}
    for i, item in enumerate(conditions, 1):
        name = mapping(item, 'Điều kiện').get('name')
        if not isinstance(name, str) or not name.strip() or name in ranks:
            raise ValueError('Điều kiện thiếu tên hoặc trùng tên.')
        ranks[name] = i
        if not isinstance(item.get('expression'), str) or not item['expression'].strip():
            warnings.append('Thiếu biểu thức của điều kiện số ' + str(i))
    sources = [(None, template)] + list(mapping(template.get('parameterGroups', {}), 'parameterGroups').items())
    out, seen = [], set()
    pairs = 0
    for group, source in sources:
        if group is not None and 'parameters' not in mapping(source, 'Nhóm tham số'):
            if set(source)-{'description'}:
                raise ValueError('Nhóm thiếu parameters hoặc có trường không hỗ trợ.')
            warnings.append('Nhóm rỗng '+group+' · không có tham số.')
            continue
        for key, spec in mapping(source.get('parameters', {}), 'parameters').items():
            if not key.strip() or key in seen:
                raise ValueError('Tên biến trống hoặc trùng giữa các nhóm.')
            seen.add(key)
            if prefixes and not key.startswith(tuple(prefixes)):
                continue
            mapping(spec, key)
            values = mapping(spec.get('conditionalValues', {}), key + ' conditionalValues')
            kind = spec.get('valueType')
            if kind is not None and not isinstance(kind, str):
                raise ValueError(key + ' có valueType không hợp lệ.')
            names = [n for n in ranks if n in values]
            unknown = [n for n in values if n not in ranks]
            if unknown:
                warnings.append(key + ' tham chiếu điều kiện chưa khai báo. Chưa rõ thứ tự ưu tiên.')
            branches = []
            for n in names + unknown:
                branches.append({'condition': n, 'rank': ranks.get(n),
                                 **decode(values[n], kind, key + ' / ' + n, warnings)})
            pairs += len(branches)
            if 'defaultValue' in spec:
                fallback = decode(spec['defaultValue'], kind, key + ' / Default', warnings)
                pairs += 1
            else:
                if not values:
                    raise ValueError(key + ' không có giá trị nào. Kiểm tra bản xuất.')
                fallback = {'missing': True}
            branches.append({'condition': None, 'default': True, **fallback})
            out.append({'group': group, 'key': key, 'valueType': kind,
                        'unknownPriority': unknown, 'branches': branches})
    if not seen:
        warnings.append('Template trống. Kiểm tra đúng dự án và môi trường trước khi kết luận.')
    elif not out:
        warnings.append('Bộ lọc không khớp. Chạy lại không dùng --prefix.')
    version = mapping(template.get('version', {}), 'version')
    return {'skillVersion': VERSION, 'templateVersion': version.get('versionNumber'),
            'conditions': conditions, 'parameters': out,
            'counts': {'keys': len(out), 'values': pairs,
                       'missingDefaults': sum(b.get('missing', False) for r in out for b in r['branches']),
                       'appDefaults': sum(b.get('useInAppDefault', False) for r in out for b in r['branches'])},
            'warnings': warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--prefix', action='append', default=[])
    parser.add_argument('--summary', action='store_true', help='Chỉ hiện số lượng và cảnh báo')
    opts = parser.parse_args()
    try:
        result = inventory(loads(opts.snapshot.read_text(encoding='utf-8-sig')), opts.prefix)
        if opts.summary:
            result = {k: v for k, v in result.items() if k not in ('conditions','parameters')}
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
