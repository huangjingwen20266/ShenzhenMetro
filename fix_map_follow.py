# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'r', encoding='utf-8').read()

# 完全重写鼠标事件处理，实现鼠标跟随（无需点击）
new_script = '''
        // 地图跟随鼠标移动（无需点击，直接移动鼠标即可拖动）
        let isFollowing = true; // 默认开启跟随
        
        document.getElementById('mapViewer').addEventListener('mousemove', function(e) {
            if (!isFollowing) return;
            
            // 计算鼠标相对于视口中心的位置
            const viewer = document.getElementById('mapViewer');
            const rect = viewer.getBoundingClientRect();
            const centerX = rect.left + rect.width / 2;
            const centerY = rect.top + rect.height / 2;
            
            // 根据鼠标偏离中心的距离调整平移（灵敏度可调）
            const sensitivity = 0.8;
            const offsetX = (e.clientX - centerX) * sensitivity;
            const offsetY = (e.clientY - centerY) * sensitivity;
            
            pointX = offsetX;
            pointY = offsetY;
            updateTransform();
        });
        
        // 点击切换跟随模式
        document.getElementById('mapViewer').addEventListener('click', function(e) {
            isFollowing = !isFollowing;
            mapWrapper.style.cursor = isFollowing ? 'grab' : 'default';
            const status = isFollowing ? '已开启' : '已关闭';
            console.log('地图跟随模式：' + status);
        });
        
        // 鼠标滚轮缩放
        document.getElementById('mapViewer').addEventListener('wheel', function(e) {
            e.preventDefault();
            const delta = e.deltaY > 0 ? 0.8 : 1.25;
            const oldScale = scale;
            scale = Math.max(Math.min(scale * delta, 5), 0.1);
            
            // 以鼠标位置为中心缩放
            const rect = mapWrapper.getBoundingClientRect();
            const mouseX = e.clientX - rect.left;
            const mouseY = e.clientY - rect.top;
            
            pointX = mouseX - (mouseX - pointX) * (scale / oldScale);
            pointY = mouseY - (mouseY - pointY) * (scale / oldScale);
            
            updateTransform();
        }, { passive: false });
        
        // 双击适应屏幕
        document.getElementById('mapViewer').addEventListener('dblclick', function(e) {
            fitToScreen();
        });
        
        // 键盘控制
        document.addEventListener('keydown', function(e) {
            if (e.key === '+' || e.key === '=') {
                zoomIn();
            } else if (e.key === '-') {
                zoomOut();
            } else if (e.key === '0') {
                resetView();
            } else if (e.key === 'f' || e.key === 'F') {
                fitToScreen();
            } else if (e.key === 'm' || e.key === 'M') {
                isFollowing = !isFollowing;
                alert('地图跟随模式：' + (isFollowing ? '开启' : '关闭'));
            }
        });
        
        // 初始化
        window.addEventListener('load', function() {
            metroMap.onload = function() {
                fitToScreen();
            };
            mapWrapper.style.cursor = 'grab';
        });
        
        // 窗口大小改变时重新适配
        window.addEventListener('resize', function() {
            fitToScreen();
        });
'''

# 替换旧的脚本部分
import re
# 找到旧的脚本部分（从鼠标事件开始到初始化结束）
old_pattern = r'// 鼠标滚轮缩放[\s\S]*?window\.addEventListener\(\'resize\', function\(\) \{[\s\S]*?fitToScreen\(\);[\s\S]*?\}\);'

content = re.sub(old_pattern, new_script, content)

open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'w', encoding='utf-8').write(content)
print('已更新：地图现在跟随鼠标移动（无需点击）')
print('提示：点击地图可切换跟随模式，按 M 键也可切换')
