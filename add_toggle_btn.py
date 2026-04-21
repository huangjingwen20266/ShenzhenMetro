# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'r', encoding='utf-8').read()

# 1. 在头部控制栏添加切换按钮
old_controls = '''<div class="map-controls">
                <button class="control-btn" onclick="zoomOut()">− 缩小</button>
                <span class="zoom-level" id="zoomLevel">100%</span>
                <button class="control-btn" onclick="zoomIn()">放大 +</button>
                <button class="control-btn" onclick="resetView()">重置视图</button>
                <button class="control-btn" onclick="fitToScreen()">适应屏幕</button>
            </div>'''

new_controls = '''<div class="map-controls">
                <button class="control-btn" onclick="zoomOut()">− 缩小</button>
                <span class="zoom-level" id="zoomLevel">100%</span>
                <button class="control-btn" onclick="zoomIn()">放大 +</button>
                <button class="control-btn" onclick="resetView()">重置视图</button>
                <button class="control-btn" onclick="fitToScreen()">适应屏幕</button>
                <button class="control-btn" id="toggleFollowBtn" onclick="toggleFollowMode()" style="background: rgba(64, 192, 87, 0.2); border-color: #40c057; color: #40c057;">
                    🖱️ 跟随模式：开
                </button>
            </div>'''

if old_controls in content:
    content = content.replace(old_controls, new_controls)
    print("已添加跟随模式切换按钮")
else:
    print("未找到控制栏，尝试其他位置")

# 2. 添加切换功能的 JS 函数（在 script 标签内）
# 找到 script 结束标签前插入函数
toggle_func = '''
        // 切换跟随模式
        function toggleFollowMode() {
            isFollowing = !isFollowing;
            const btn = document.getElementById('toggleFollowBtn');
            if (btn) {
                btn.textContent = isFollowing ? '🖱️ 跟随模式：开' : '🖱️ 跟随模式：关';
                btn.style.background = isFollowing ? 'rgba(64, 192, 87, 0.2)' : 'rgba(150, 150, 150, 0.2)';
                btn.style.borderColor = isFollowing ? '#40c057' : '#95a5a6';
                btn.style.color = isFollowing ? '#40c057' : '#95a5a6';
            }
            mapWrapper.style.cursor = isFollowing ? 'grab' : 'default';
            console.log('地图跟随模式：' + (isFollowing ? '开启' : '关闭'));
        }
'''

# 在 window.addEventListener('load' 之前插入函数
if 'function toggleFollowMode' not in content:
    content = content.replace("window.addEventListener('load', function() {", toggle_func + "\n        window.addEventListener('load', function() {")
    print("已添加切换函数")

open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'w', encoding='utf-8').write(content)
print("✅ 地图页面更新完成：已添加跟随模式切换按钮")
