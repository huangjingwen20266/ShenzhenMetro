# -*- coding: utf-8 -*-
import urllib.request
import urllib.parse
import json

start = urllib.parse.quote('罗湖')
end = urllib.parse.quote('机场东')
url = f'http://localhost:5000/project45/search?start={start}&end={end}'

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
    for i, p in enumerate(data['path'][:8]):
        line_info = f" ({p['line']})" if p.get('line') else ""
        dir_info = f" -> {p['direction']}" if p.get('direction') else ""
        station_type = " [换乘]" if p.get('type') == 'transfer' else ""
        print(f"  {i+1}. {p['station']}{line_info}{dir_info}{station_type}")
    if len(data['path']) > 8:
        print(f"  ... 共 {len(data['path'])} 个站点")
    print('\n算法优化效果:')
    print(f'  - 总权重优化：优先选择换乘少的路线')
    print(f'  - 换乘惩罚：每次换乘相当于多经过 3 个站')
else:
    print('搜索失败:', data.get('error'))
