# -*- coding: utf-8 -*-
import urllib.request
import urllib.parse
import json

def test_route(start, end):
    s = urllib.parse.quote(start)
    e = urllib.parse.quote(end)
    url = f'http://localhost:5000/project45/search?start={s}&end={e}'
    resp = urllib.request.urlopen(url)
    data = json.loads(resp.read().decode('utf-8'))
    
    if data.get('success'):
        print(f'\n{start} -> {end}')
        print(f'  站数：{data["stations_count"]}, 换乘：{data["transfer_count"]}')
        print(f'  路径线路:')
        lines_used = []
        for p in data['path']:
            if p.get('line') and p['line'] not in lines_used:
                lines_used.append(p['line'])
        for i, line in enumerate(lines_used, 1):
            marker = " [优先]" if "11号线" in line else " [慢线]" if "1号线" in line else ""
            print(f'    {i}. {line}{marker}')
        return lines_used
    else:
        print(f'{start} -> {end}: 失败 - {data.get("error")}')
        return []

print("测试线路优先级优化效果：")
print("=" * 50)

# 测试 1：可能用到 11 号线的路线
test_route('红岭南', '碧头')

# 测试 2：可能用到 1 号线的路线
test_route('罗湖', '机场东')

# 测试 3：跨线路线
test_route('福田', '松岗')

print("\n" + "=" * 50)
print("优化规则：")
print("  1. 11 号线（快线）优先使用")
print("  2. 1 号线（慢线）最后考虑")
print("  3. 其他线路按站点密度排序")
print("  4. 换乘惩罚保留，但线路权重优先级更高")
