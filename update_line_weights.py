# -*- coding: utf-8 -*-
import json

# 读取线路数据
lines_data = {}
with open('E:/桌面/创作/深圳地铁系统/project45/metro_lines.txt', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if ':' in line:
            name, stations_str = line.split(':', 1)
            stations = [s.strip() for s in stations_str.split(',') if s.strip()]
            lines_data[name] = stations

# 计算站点密度（站点数 / 线路数，这里用站点数代表密度，站点越少密度越低，速度越快）
# 但实际应该用：线路长度/站点数，这里简化为：站点数越少，权重越低（越快）
# 特殊规则：
# 1. 11号线：优先级最高（权重最低）
# 2. 1号线：优先级最低（权重最高）
# 3. 其他：按站点数排序（站点少=快=权重低）

line_priority = {}
priority_order = []

# 1. 11号线 优先
if '11号线' in lines_data:
    priority_order.append('11号线')

# 2. 其他线路按站点数排序（站点少 -> 快）
other_lines = [(name, len(stations)) for name, stations in lines_data.items() if name != '11号线']
other_lines.sort(key=lambda x: x[1])  # 按站点数升序

for name, count in other_lines:
    if name not in priority_order:
        priority_order.append(name)

# 3. 1号线 强制放到最后
if '1号线' in priority_order:
    priority_order.remove('1号线')
    priority_order.append('1号线')

print("线路优先级排序（从高到低）：")
for i, line in enumerate(priority_order):
    print(f"  {i+1}. {line} ({len(lines_data[line])} 站)")

# 生成权重映射（优先级越高，权重越低）
# 基础权重：1，每降一级，权重 +0.5
line_weights = {}
base_weight = 1.0
step = 0.3  # 每降一级，权重增加 0.3

for i, line in enumerate(priority_order):
    line_weights[line] = base_weight + (i * step)

print("\n线路权重配置：")
for line, weight in sorted(line_weights.items(), key=lambda x: x[1]):
    print(f"  {line}: {weight:.2f}")

# 保存到配置文件
with open('E:/桌面/创作/深圳地铁系统/project45/line_weights_config.json', 'w', encoding='utf-8') as f:
    json.dump(line_weights, f, ensure_ascii=False, indent=2)

print("\n✅ 已生成线路权重配置文件：line_weights_config.json")
