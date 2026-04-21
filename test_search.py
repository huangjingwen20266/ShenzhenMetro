# -*- coding: utf-8 -*-
import urllib.request
import json

url = 'http://localhost:5000/project45/search?start=罗湖&end=机场东'
resp = urllib.request.urlopen(url)
data = json.loads(resp.read().decode('utf-8'))

if data.get('success'):
    print('搜索成功！')
    print('起点:', data['start'])
    print('终点:', data['end'])
    print('途经站数:', data['stations_count'])
    print('换乘次数:', data['transfer_count'])
    print('预计时间:', data['stations_count'] * 2.5, '分钟')
    print('\n路径预览:')
    for i, p in enumerate(data['path'][:10]):
        line_info = f" ({p['line']})" if p.get('line') else ""
        dir_info = f" -> {p['direction']}" if p.get('direction') else ""
        print(f"  {i+1}. {p['station']}{line_info}{dir_info}")
    if len(data['path']) > 10:
        print(f"  ... 共 {len(data['path'])} 个站点")
else:
    print('搜索失败:', data.get('error'))
