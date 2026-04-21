from flask import Flask, render_template, request, jsonify, send_from_directory, redirect
import os
from datetime import datetime

app = Flask(__name__)

# 数据文件路径
LINES_FILE = 'metro_lines.txt'
HISTORY_FILE = 'metro_history.txt'
METRO_IMAGE_PATH = r'E:\桌面\图片（地铁）\1.jpg'

# 管理员密码
ADMIN_PASSWORD = '17881472478'

# 线路别名映射（处理 2 号线和 8 号线合并等情况）
LINE_ALIASES = {
    '2号线': '2号线/8号线',
    '8号线': '2号线/8号线',
    '二号线': '2号线/8号线',
    '八号线': '2号线/8号线',
    '2号线 (8 号线)': '2号线/8号线',
}

# 线路方向定义（每个线路的两个端点方向）
LINE_DIRECTIONS = {
    '1号线': {'direction1': '罗湖', 'direction2': '机场东', 'color': '#f7d51d'},
    '2号线/8号线': {'direction1': '赤湾', 'direction2': '小梅沙', 'color': '#00b894'},
    '3号线': {'direction1': '福保', 'direction2': '双龙', 'color': '#00b894'},
    '4号线': {'direction1': '牛湖', 'direction2': '福田口岸', 'color': '#ff7675'},
    '5号线': {'direction1': '赤湾', 'direction2': '黄贝岭', 'color': '#fdcb6e'},
    '6号线': {'direction1': '科学馆', 'direction2': '松岗', 'color': '#a29bfe'},
    '6号线支线': {'direction1': '光明城', 'direction2': '深理工', 'color': '#a29bfe'},
    '7号线': {'direction1': '深大丽湖', 'direction2': '太安', 'color': '#e17055'},
    '9号线': {'direction1': '前湾', 'direction2': '文锦', 'color': '#00cec9'},
    '10号线': {'direction1': '福田口岸', 'direction2': '双拥街', 'color': '#6c5ce7'},
    '11号线': {'direction1': '红岭南', 'direction2': '碧头', 'color': '#6c5ce7'},
    '12号线': {'direction1': '左炮台东', 'direction2': '海上田园东', 'color': '#fab1a0'},
    '13号线': {'direction1': '深圳湾口岸', 'direction2': '上屋', 'color': '#fd79a8'},
    '14号线': {'direction1': '岗厦北', 'direction2': '沙田', 'color': '#00b894'},
    '16号线': {'direction1': '园山', 'direction2': '双龙', 'color': '#e84393'},
    '20号线': {'direction1': '会展城', 'direction2': '机场北', 'color': '#fd79a8'},
}

def init_default_data():
    """初始化默认地铁数据"""
    if not os.path.exists(LINES_FILE):
        print("创建默认地铁数据...")
        default_lines = [
            "11 号线：红岭南，华强南，福星，岗厦北，福田，车公庙，红树湾南，后海，南山，前海湾，宝安，碧海湾，机场，机场北，福永，桥头，塘尾，马安山，沙井，后亭，松岗，碧头",
            "12 号线：左炮台东，太子湾，海上世界，花果山，四海，南油，南光，南山，桃园，南头古城，中山公园，同乐南，新安公园，灵芝，上川，流塘，宝安客运站，宝田一路，平峦山，西乡桃源，钟屋南，黄田，兴围，机场东，福围，怀德，福永，桥头西，福海西，国展，国展北，海上田园南站，海上田园东，蚝乡，沙蚝，沙井古墟，步涌，朗下，松岗",
            "1 号线：罗湖，国贸，老街，大剧院，科学馆，华强路，岗厦，会展中心，购物公园，香蜜湖，车公庙，竹子林，侨城东，华侨城，世界之窗，白石洲，高新园，深大，桃园，大新，鲤鱼门，前海湾，新安，宝安中心，宝体，坪洲，西乡，固戍，后瑞，机场东"
        ]
        with open(LINES_FILE, 'w', encoding='utf-8') as f:
            for line in default_lines:
                f.write(line + '\n')
        print("默认数据创建完成")

def normalize_line_name(line_name):
    """标准化线路名称，处理别名"""
    line_name = line_name.strip()
    for alias, canonical in LINE_ALIASES.items():
        if line_name == alias:
            return canonical
    return line_name

def read_lines_file():
    """读取线路文件"""
    lines = {}
    if os.path.exists(LINES_FILE):
        with open(LINES_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and ':' in line:
                    parts = line.split(':', 1)
                    if len(parts) == 2:
                        line_name = normalize_line_name(parts[0].strip())
                        stations_str = parts[1].strip()
                        stations = [s.strip() for s in stations_str.split(',') if s.strip()]
                        lines[line_name] = stations
    return lines

def write_lines_file(lines_data):
    """写入线路文件"""
    with open(LINES_FILE, 'w', encoding='utf-8') as f:
        for line_name, stations in lines_data.items():
            f.write(f"{line_name}:{','.join(stations)}\n")

def get_line_directions(line_name):
    """获取线路的方向信息"""
    normalized_name = normalize_line_name(line_name)
    return LINE_DIRECTIONS.get(normalized_name, {'direction1': '未知', 'direction2': '未知', 'color': '#95a5a6'})

def get_direction_from_station(station, line_name):
    """根据站点获取该线路的行驶方向"""
    normalized_name = normalize_line_name(line_name)
    directions = LINE_DIRECTIONS.get(normalized_name)
    if not directions:
        return None
    lines = read_lines_file()
    if normalized_name not in lines:
        return None
    stations = lines[normalized_name]
    if station not in stations:
        return None
    station_index = stations.index(station)
    mid_point = len(stations) // 2
    if station_index < mid_point:
        return directions['direction2']
    else:
        return directions['direction1']

def build_graph():
    """构建地铁网络图"""
    graph = {}
    lines = read_lines_file()
    
    for line_name, stations in lines.items():
        for i, station in enumerate(stations):
            if station not in graph:
                graph[station] = []
            
            # 连接前一个站点
            if i > 0:
                prev_station = stations[i-1]
                # 避免重复连接
                if not any(conn['to'] == prev_station for conn in graph[station]):
                    graph[station].append({
                        'to': prev_station,
                        'line': line_name,
                        'weight': 1
                    })
            
            # 连接后一个站点
            if i < len(stations) - 1:
                next_station = stations[i+1]
                # 避免重复连接
                if not any(conn['to'] == next_station for conn in graph[station]):
                    graph[station].append({
                        'to': next_station,
                        'line': line_name,
                        'weight': 1
                    })
    
    return graph

def find_shortest_path(start, end):
    """查找最优路径（Dijkstra 算法，考虑换乘惩罚）"""
    import heapq
    
    graph = build_graph()
    transfer_penalty = 3
    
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
    
    return None

def format_path_with_direction(path, lines_used):
    """格式化路径输出，包含方向信息"""
    if not path or len(path) < 2:
        return path
    result = []
    current_line = None
    for i, station in enumerate(path):
        if i == 0:
            result.append({
                'station': station,
                'type': 'start',
                'line': None,
                'direction': None,
                'color': '#2ecc71'
            })
            continue
        current_line_info = None
        for j, (st, line) in enumerate(lines_used):
            if st == station:
                current_line_info = line
                break
        if not current_line_info:
            current_line_info = lines_used[i-1][1] if i-1 < len(lines_used) else None
        
        if i > 1 and current_line_info != current_line:
            prev_line = current_line
            direction = get_direction_from_station(station, current_line_info)
            line_info = get_line_directions(current_line_info)
            result.append({
                'station': station,
                'type': 'transfer',
                'line': current_line_info,
                'from_line': prev_line,
                'direction': f"往{direction}",
                'color': line_info.get('color', '#f1c40f'),
                'direction_color': line_info.get('color', '#f1c40f')
            })
        else:
            direction = get_direction_from_station(station, current_line_info) if i > 0 else None
            line_info = get_line_directions(current_line_info) if current_line_info else {}
            result.append({
                'station': station,
                'type': 'normal',
                'line': current_line_info,
                'direction': f"往{direction}" if direction else None,
                'color': line_info.get('color', '#3498db')
            })
        current_line = current_line_info
    if result:
        result[-1]['type'] = 'end'
        result[-1]['color'] = '#e74c3c'
    return result

def get_all_stations():
    """获取所有站点（去重）"""
    try:
        lines = read_lines_file()
        stations = set()
        for stations_list in lines.values():
            for station in stations_list:
                station_clean = station.strip()
                if station_clean:
                    stations.add(station_clean)
        return list(stations)
    except Exception as e:
        print(f"获取站点列表出错：{e}")
        return []

def get_lines_count():
    """获取线路数量"""
    return len(read_lines_file())

def get_stations_count():
    """获取站点总数"""
    return len(get_all_stations())

def get_image_path():
    """获取地铁地图图片路径"""
    if os.path.exists(METRO_IMAGE_PATH):
        return METRO_IMAGE_PATH
    return None

@app.route('/project45')
def index():
    """主页面"""
    init_default_data()
    lines_count = get_lines_count()
    stations_count = get_stations_count()
    image_path = get_image_path()
    return render_template('index.html', lines_count=lines_count, stations_count=stations_count, has_image=image_path is not None)

@app.route('/project45/search')
def search_path():
    """搜索路径接口"""
    try:
        start = request.args.get('start', '').strip()
        end = request.args.get('end', '').strip()
        
        if not start or not end:
            return jsonify({'error': '请输入起始站和终点站'})
        
        if start == end:
            return jsonify({'error': '起始站和终点站不能相同'})
        
        # 获取所有站点（使用缓存避免重复读取）
        all_stations = get_all_stations()
        
        # 模糊匹配站点名称（处理可能的空格或简写）
        def find_station(name, station_list):
            # 精确匹配
            if name in station_list:
                return name
            # 模糊匹配（去除空格后比较）
            name_clean = name.replace(' ', '').replace(',', '').replace('，', '')
            for station in station_list:
                if station.replace(' ', '').replace(',', '').replace('，', '') == name_clean:
                    return station
            return None
        
        actual_start = find_station(start, all_stations)
        actual_end = find_station(end, all_stations)
        
        if not actual_start:
            return jsonify({'error': f'起始站"{start}"不存在，请检查名称'})
        if not actual_end:
            return jsonify({'error': f'终点站"{end}"不存在，请检查名称'})
        
        # 查找路径
        path = find_shortest_path(actual_start, actual_end)
        
        if path:
            stations_count = len([p for p in path if p['type'] not in ['start', 'end']])
            transfer_count = len([p for p in path if p['type'] == 'transfer'])
            return jsonify({
                'success': True,
                'path': path,
                'start': actual_start,
                'end': actual_end,
                'stations_count': stations_count,
                'transfer_count': transfer_count
            })
        else:
            return jsonify({'error': '找不到可行路线，请检查站点名称或网络状态'})
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'搜索出错：{str(e)}'})

@app.route('/project45/api/stations')
def get_stations_api():
    """获取所有站点 API"""
    return jsonify({'success': True, 'stations': sorted(get_all_stations())})

@app.route('/project45/api/lines')
def get_lines_api():
    """获取所有线路 API"""
    return jsonify({'success': True, 'lines': read_lines_file()})

@app.route('/project45/metro-image')
def serve_metro_image():
    """提供地铁地图图片"""
    image_path = get_image_path()
    if image_path and os.path.exists(image_path):
        return send_from_directory(os.path.dirname(image_path), os.path.basename(image_path))
    return jsonify({'error': '图片不存在'}), 404

@app.route('/project45/map')
def metro_map_view():
    """地铁地图缩放查看页面"""
    return render_template('metro_map.html')

@app.route('/project45/api/import-lines', methods=['POST'])
def import_lines():
    """批量导入线路"""
    try:
        data = request.get_json()
        lines_data = data.get('lines', {})
        if not lines_data:
            return jsonify({'success': False, 'message': '没有线路数据'})
        existing_lines = read_lines_file()
        for line_name, stations in lines_data.items():
            normalized_name = normalize_line_name(line_name)
            if isinstance(stations, str):
                stations = [s.strip() for s in stations.split(',') if s.strip()]
            existing_lines[normalized_name] = stations
        write_lines_file(existing_lines)
        return jsonify({
            'success': True,
            'message': f'成功导入 {len(lines_data)} 条线路',
            'lines_count': len(existing_lines)
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'导入失败：{str(e)}'})

@app.route('/project45/api/update-line', methods=['POST'])
def update_line():
    """更新单条线路"""
    try:
        data = request.get_json()
        line_name = data.get('line_name', '').strip()
        stations_str = data.get('stations', '').strip()
        if not line_name or not stations_str:
            return jsonify({'success': False, 'message': '线路名称和站点不能为空'})
        lines = read_lines_file()
        normalized_name = normalize_line_name(line_name)
        stations = [s.strip() for s in stations_str.split(',') if s.strip()]
        lines[normalized_name] = stations
        write_lines_file(lines)
        return jsonify({
            'success': True,
            'message': f'线路 {normalized_name} 已更新'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'更新失败：{str(e)}'})

# 后台管理路由
@app.route('/project45/admin')
def admin_panel():
    """管理员后台页面"""
    lines = read_lines_file()
    lines_count = len(lines)
    stations_count = get_stations_count()
    # 读取搜索历史
    history_count = 0
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            history_count = sum(1 for _ in f)
    return render_template('admin.html', lines=lines, lines_count=lines_count, stations_count=stations_count, history_count=history_count)

@app.route('/project45/admin/login', methods=['POST'])
def admin_login():
    """管理员登录"""
    data = request.get_json()
    password = data.get('password', '')
    if password == ADMIN_PASSWORD:
        return jsonify({'success': True})
    return jsonify({'success': False, 'message': '密码错误'})

@app.route('/project45/admin/add_line', methods=['POST'])
def admin_add_line():
    """添加新线路"""
    line_name = request.form.get('line_name', '').strip()
    stations_str = request.form.get('stations', '').strip()
    if not line_name or not stations_str:
        return redirect('/project45/admin?error=线路名称和站点不能为空')
    lines = read_lines_file()
    normalized_name = normalize_line_name(line_name)
    stations = [s.strip() for s in stations_str.split(',') if s.strip()]
    lines[normalized_name] = stations
    write_lines_file(lines)
    return redirect('/project45/admin?success=线路添加成功')

@app.route('/project45/admin/update_line', methods=['POST'])
def admin_update_line():
    """更新线路"""
    line_name = request.form.get('line_name', '').strip()
    stations_str = request.form.get('stations', '').strip()
    if not line_name or not stations_str:
        return redirect('/project45/admin?error=线路名称和站点不能为空')
    lines = read_lines_file()
    normalized_name = normalize_line_name(line_name)
    stations = [s.strip() for s in stations_str.split(',') if s.strip()]
    lines[normalized_name] = stations
    write_lines_file(lines)
    return redirect('/project45/admin?success=线路更新成功')

@app.route('/project45/admin/delete_line')
def admin_delete_line():
    """删除线路"""
    line_name = request.args.get('name', '').strip()
    if line_name:
        lines = read_lines_file()
        normalized_name = normalize_line_name(line_name)
        if normalized_name in lines:
            del lines[normalized_name]
            write_lines_file(lines)
    return redirect('/project45/admin?success=线路删除成功')

@app.route('/project45/admin/clear_history')
def admin_clear_history():
    """清空搜索历史"""
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
    return redirect('/project45/admin?success=搜索历史已清空')

@app.route('/project45/admin/directions')
def admin_directions():
    """方向配置页面"""
    co_lines = load_co_lines()
    return render_template('directions.html', LINE_DIRECTIONS=LINE_DIRECTIONS, co_lines=co_lines)

@app.route('/project45/admin/save_directions', methods=['POST'])
def save_directions():
    """保存方向配置"""
    try:
        # 读取所有方向配置
        for line_name, directions in LINE_DIRECTIONS.items():
            dir1 = request.form.get(f'dir1_{line_name}')
            dir2 = request.form.get(f'dir2_{line_name}')
            color = request.form.get(f'color_{line_name}')
            if dir1 and dir2:
                LINE_DIRECTIONS[line_name]['direction1'] = dir1
                LINE_DIRECTIONS[line_name]['direction2'] = dir2
                if color:
                    LINE_DIRECTIONS[line_name]['color'] = color
        
        # 将配置写入配置文件（可选）
        config_file = 'directions_config.json'
        import json
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(LINE_DIRECTIONS, f, ensure_ascii=False, indent=2)
        
        return redirect('/project45/admin/directions?success=方向配置已保存')
    except Exception as e:
        return redirect(f'/project45/admin/directions?error=保存失败：{str(e)}')

@app.route('/project45/api/import-backup', methods=['POST'])
def import_backup():
    """一键导入备份数据"""
    try:
        import shutil
        # 备份文件路径
        backup_lines = r'E:\桌面\创作\深圳地铁系统 - 副本\project45\metro_lines.txt'
        backup_history = r'E:\桌面\创作\深圳地铁系统 - 副本\project45\metro_history.txt'
        
        # 目标文件路径
        target_lines = LINES_FILE
        target_history = HISTORY_FILE
        
        # 复制线路文件
        if os.path.exists(backup_lines):
            shutil.copy2(backup_lines, target_lines)
            lines_count = len(read_lines_file())
        else:
            return jsonify({'success': False, 'message': '备份线路文件不存在'})
        
        # 复制历史文件（可选）
        if os.path.exists(backup_history):
            shutil.copy2(backup_history, target_history)
            history_count = '已导入'
        else:
            history_count = '无备份'
        
        return jsonify({
            'success': True,
            'message': f'成功导入备份数据！线路数：{lines_count}，历史记录：{history_count}',
            'lines_count': lines_count
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'导入失败：{str(e)}'})

@app.route('/project45/api/import-manual', methods=['POST'])
def import_manual():
    """手动导入文件"""
    try:
        import shutil
        lines_file = request.files.get('lines_file')
        history_file = request.files.get('history_file')
        
        if not lines_file:
            return jsonify({'success': False, 'message': '未选择线路文件'})
        
        # 保存线路文件
        lines_path = os.path.join(app.root_path, LINES_FILE)
        lines_file.save(lines_path)
        
        # 保存历史文件（可选）
        if history_file:
            history_path = os.path.join(app.root_path, HISTORY_FILE)
            history_file.save(history_path)
        
        lines_count = len(read_lines_file())
        
        return jsonify({
            'success': True,
            'message': f'成功导入文件！线路数：{lines_count}',
            'lines_count': lines_count
        })
    except Exception as e:
        return jsonify({'success': False, 'message': f'导入失败：{str(e)}'})

@app.route('/project45/import')
def import_page():
    """导入页面"""
    return render_template('import.html')

# 共线配置路由
CO_LINES_FILE = 'co_lines_config.json'

def load_co_lines():
    """加载共线配置"""
    if os.path.exists(CO_LINES_FILE):
        try:
            with open(CO_LINES_FILE, 'r', encoding='utf-8') as f:
                import json
                return json.load(f)
        except:
            return []
    return []

def save_co_lines(co_lines):
    """保存共线配置"""
    import json
    with open(CO_LINES_FILE, 'w', encoding='utf-8') as f:
        json.dump(co_lines, f, ensure_ascii=False, indent=2)

@app.route('/project45/admin/co_lines')
def admin_co_lines():
    """共线配置页面"""
    co_lines = load_co_lines()
    lines = read_lines_file()
    return render_template('co_lines.html', co_lines=co_lines, lines=lines.keys())

@app.route('/project45/admin/co_lines/add', methods=['POST'])
def add_co_line():
    """添加共线配置"""
    try:
        name = request.form.get('name', '').strip()
        lines = request.form.getlist('lines')
        start_station = request.form.get('start_station', '').strip()
        end_station = request.form.get('end_station', '').strip()
        description = request.form.get('description', '').strip()
        
        if not name or not lines or not start_station or not end_station:
            return redirect('/project45/admin/co_lines?error=请填写完整信息')
        
        co_lines = load_co_lines()
        new_co_line = {
            'id': f'co_{len(co_lines) + 1}',
            'name': name,
            'lines': lines,
            'start_station': start_station,
            'end_station': end_station,
            'description': description
        }
        co_lines.append(new_co_line)
        save_co_lines(co_lines)
        
        return redirect('/project45/admin/co_lines?success=共线配置已添加')
    except Exception as e:
        return redirect(f'/project45/admin/co_lines?error=添加失败：{str(e)}')

@app.route('/project45/admin/co_lines/delete')
def delete_co_line():
    """删除共线配置"""
    try:
        co_id = request.args.get('id', '').strip()
        if co_id:
            co_lines = load_co_lines()
            co_lines = [cl for cl in co_lines if cl.get('id') != co_id]
            save_co_lines(co_lines)
        return redirect('/project45/admin/co_lines?success=共线配置已删除')
    except Exception as e:
        return redirect(f'/project45/admin/co_lines?error=删除失败：{str(e)}')

if __name__ == '__main__':
    init_default_data()
    print("深圳地铁系统已启动！访问 http://localhost:5000/project45")
    app.run(debug=True, port=5000)
