# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/main_app.py', 'r', encoding='utf-8').read()

# 检查 build_graph 返回
if 'return graph, TRANSFER_PENALTY' in content:
    print('build_graph 返回两个值')
elif 'return graph' in content and 'TRANSFER_PENALTY' not in content.split('def find_shortest_path')[0]:
    print('build_graph 只返回 graph，需要修复')
    # 修改 build_graph 返回
    content = content.replace('return graph\n\n    return graph', 'return graph')
    # 修改 find_shortest_path 中调用
    content = content.replace('graph, transfer_penalty = build_graph()', 'graph = build_graph()\n    transfer_penalty = 3')
    open('E:/桌面/创作/深圳地铁系统/project45/main_app.py', 'w', encoding='utf-8').write(content)
    print('已修复')
else:
    print('需要手动检查')
