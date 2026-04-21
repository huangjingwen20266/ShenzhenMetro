# -*- coding: utf-8 -*-
import re

# 读取当前 main_app.py
content = open('E:/桌面/创作/深圳地铁系统/project45/main_app.py', 'r', encoding='utf-8').read()

# 1. 修改 build_graph 函数，返回权重图
old_build_graph = '''def build_graph():
    """构建地铁网络图（带权重，考虑换乘成本）"""
    graph = {}
    lines = read_lines_file()
    
    # 常量：换乘惩罚权重（换乘一次相当于多走几个站的时间）
    TRANSFER_PENALTY = 2  # 换乘一次相当于多经过 2 个站的时间
    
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
    
    return graph, TRANSFER_PENALTY'''

new_build_graph = '''def build_graph():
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
    
    return graph, TRANSFER_PENALTY'''

content = content.replace(old_build_graph, new_build_graph)

# 2. 替换 find_shortest_path 为 Dijkstra 算法
old_dijkstra = '''def find_shortest_path(start, end):
    """查找最短路径（BFS 算法）"""
    graph = build_graph()
    if start not in graph or end not in graph:
        return None
    queue = [(start, [start], [])]
    visited = {start}
    while queue:
        current_station, path, lines_used = queue.pop(0)
        if current_station == end:
            return format_path_with_direction(path, lines_used)
        for neighbor in graph.get(current_station, []):
            neighbor_station = neighbor['to']
            neighbor_line = neighbor['line']
            if neighbor_station not in visited:
                visited.add(neighbor_station)
                new_lines = lines_used + [(neighbor_station, neighbor_line)]
                queue.append((neighbor_station, path + [neighbor_station], new_lines))
    return None'''

new_dijkstra = '''def find_shortest_path(start, end):
    """查找最优路径（Dijkstra 算法，考虑换乘惩罚）"""
    import heapq
    
    graph, transfer_penalty = build_graph()
    
    if start not in graph or end not in graph:
        return None
    
    # 优先队列：(总权重，当前站点，路径，经过的线路列表，当前线路)
    # 权重 = 站点数 + 换乘次数 * 换乘惩罚
    pq = [(0, start, [start], [], None)]
    visited = {}  # station: (min_weight, last_line)
    
    while pq:
        current_weight, current_station, path, lines_used, last_line = heapq.heappop(pq)
        
        if current_station == end:
            return format_path_with_direction(path, lines_used)
        
        # 如果已经找到更优路径，跳过
        if current_station in visited:
            prev_weight, prev_line = visited[current_station]
            if current_weight > prev_weight:
                continue
        
        visited[current_station] = (current_weight, last_line)
        
        for neighbor in graph.get(current_station, []):
            neighbor_station = neighbor['to']
            neighbor_line = neighbor['line']
            edge_weight = neighbor['weight']
            
            # 计算换乘惩罚
            transfer_cost = 0
            if last_line is not None and last_line != neighbor_line:
                transfer_cost = transfer_penalty
            
            new_weight = current_weight + edge_weight + transfer_cost
            
            # 如果未访问过或找到更优路径
            if neighbor_station not in visited or new_weight < visited[neighbor_station][0]:
                new_path = path + [neighbor_station]
                new_lines = lines_used + [(neighbor_station, neighbor_line)]
                heapq.heappush(pq, (new_weight, neighbor_station, new_path, new_lines, neighbor_line))
    
    return None'''

content = content.replace(old_dijkstra, new_dijkstra)

# 保存文件
open('E:/桌面/创作/深圳地铁系统/project45/main_app.py', 'w', encoding='utf-8').write(content)
print('算法已优化：使用 Dijkstra 算法，考虑换乘惩罚')
print('   - 普通站点权重：1')
print('   - 换乘惩罚：3（相当于多经过 3 个站的时间）')
print('   - 优先选择换乘次数少的路线')
