# -*- coding: utf-8 -*-
import json
import re

# 读取权重配置
with open('E:/桌面/创作/深圳地铁系统/project45/line_weights_config.json', 'r', encoding='utf-8') as f:
    line_weights = json.load(f)

# 读取 main_app.py
content = open('E:/桌面/创作/深圳地铁系统/project45/main_app.py', 'r', encoding='utf-8').read()

# 1. 修改 build_graph 函数，使用线路权重
old_build_graph = '''def build_graph():
    """构建地铁网络图（带权重，考虑换乘成本）"""
    graph = {}
    lines = read_lines_file()
    
    # 常量：换乘惩罚权重（换乘一次相当于多走几个站的时间）
    TRANSFER_PENALTY = 3  # 换乘一次相当于多经过 3 个站的时间（约 5-8 分钟）
    
    for line_name, stations in lines.items():
        for i, station in enumerate(stations):
            if station not in graph:
                graph[station] = []
            
            # 连接前一个站点
            if i > 0:
                prev_station = stations[i-1]
                if not any(conn['to'] == prev_station for conn in graph[station]):
                    graph[station].append({
                        'to': prev_station,
                        'line': line_name,
                        'weight': 1  # 普通站点权重为 1
                    })
            
            # 连接后一个站点
            if i < len(stations) - 1:
                next_station = stations[i+1]
                if not any(conn['to'] == next_station for conn in graph[station]):
                    graph[station].append({
                        'to': next_station,
                        'line': line_name,
                        'weight': 1
                    })
    
    return graph'''

new_build_graph = '''def build_graph():
    """构建地铁网络图（带线路权重，考虑换乘成本）"""
    import json
    graph = {}
    lines = read_lines_file()
    
    # 加载线路权重配置
    try:
        with open('line_weights_config.json', 'r', encoding='utf-8') as f:
            line_weights = json.load(f)
    except:
        # 默认权重
        line_weights = {line: 1.0 for line in lines.keys()}
    
    # 常量：换乘惩罚权重
    TRANSFER_PENALTY = 3  # 换乘一次相当于多经过 3 个站的时间
    
    for line_name, stations in lines.items():
        # 获取线路权重（11 号线最低，1 号线最高）
        line_weight = line_weights.get(line_name, 2.0)
        
        for i, station in enumerate(stations):
            if station not in graph:
                graph[station] = []
            
            # 连接前一个站点
            if i > 0:
                prev_station = stations[i-1]
                if not any(conn['to'] == prev_station for conn in graph[station]):
                    graph[station].append({
                        'to': prev_station,
                        'line': line_name,
                        'weight': line_weight  # 使用线路权重
                    })
            
            # 连接后一个站点
            if i < len(stations) - 1:
                next_station = stations[i+1]
                if not any(conn['to'] == next_station for conn in graph[station]):
                    graph[station].append({
                        'to': next_station,
                        'line': line_name,
                        'weight': line_weight
                    })
    
    return graph'''

content = content.replace(old_build_graph, new_build_graph)

# 保存
open('E:/桌面/创作/深圳地铁系统/project45/main_app.py', 'w', encoding='utf-8').write(content)
print('已更新 build_graph 函数，使用线路权重配置')
