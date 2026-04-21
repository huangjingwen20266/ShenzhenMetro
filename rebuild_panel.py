# -*- coding: utf-8 -*-
# 完全重建 index.html 的左侧控制面板

new_control_panel = '''    <!-- 左侧控制面板 -->
    <div class="control-panel">
        <!-- 搜索区域 -->
        <div class="panel-section">
            <h2>路线查询</h2>
            <div class="input-group">
                <label for="start-station">起始站</label>
                <div class="input-wrapper">
                    <input type="text" id="start-station" placeholder="例如：碧海湾" autocomplete="off">
                    <div class="suggestions" id="start-suggestions"></div>
                </div>
            </div>
            <div class="input-group">
                <label for="end-station">终点站</label>
                <div class="input-wrapper">
                    <input type="text" id="end-station" placeholder="例如：南光" autocomplete="off">
                    <div class="suggestions" id="end-suggestions"></div>
                </div>
            </div>
            <div class="button-group">
                <button class="btn btn-primary" onclick="searchRoute()">
                    查询路线
                </button>
                <button class="btn btn-secondary" onclick="swapStations()">
                    交换站点
                </button>
            </div>
        </div>

        <!-- 快捷路线 -->
        <div class="panel-section">
            <h2>快捷路线</h2>
            <div class="quick-routes">
                <button class="quick-route-btn" onclick="setExample('碧海湾', '南光')">
                    碧海湾 → 南光
                </button>
                <button class="quick-route-btn" onclick="setExample('罗湖', '机场东')">
                    罗湖 → 机场东
                </button>
                <button class="quick-route-btn" onclick="setExample('福田', '南山')">
                    福田 → 南山
                </button>
                <button class="quick-route-btn" onclick="setExample('宝安中心', '世界之窗')">
                    宝安中心 → 世界之窗
                </button>
            </div>
        </div>

        <!-- 地图查看 -->
        <div class="panel-section">
            <a href="/project45/map" class="btn" style="display: block; text-align: center; background: rgba(77,171,247,0.2); border: 2px solid #4dabf7; color: #4dabf7; padding: 15px; border-radius: 8px; text-decoration: none; font-size: 16px;">
                🗺️ 查看地铁地图（支持缩放）
            </a>
        </div>

        <!-- 管理入口 -->
        <div class="panel-section">
            <button class="admin-btn" onclick="showAdminLogin()">
                数据管理后台
            </button>
        </div>
    </div>'''

content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 找到主内容区域的开始和结束
start_marker = '<!-- 左侧控制面板 -->'
end_marker = '<!-- 右侧结果区域 -->'

if start_marker in content and end_marker in content:
    # 替换整个左侧控制面板
    import re
    pattern = r'<!-- 左侧控制面板 -->[\s\S]*?<!-- 右侧结果区域 -->'
    content = re.sub(pattern, new_control_panel + '\n\n    ' + end_marker, content)
    print('已完全重建左侧控制面板')
else:
    print('错误：找不到标记')
    print('start_marker found:', start_marker in content)
    print('end_marker found:', end_marker in content)

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
