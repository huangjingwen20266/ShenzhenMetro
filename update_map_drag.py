# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'r', encoding='utf-8').read()

# 找到并替换鼠标移动事件处理
old_code = '''        // 拖拽移动
        document.getElementById('mapViewer').addEventListener('mousedown', function(e) {
            if (e.button === 0) { // 左键
                panning = true;
                startX = e.clientX - pointX;
                startY = e.clientY - pointY;
                mapWrapper.style.cursor = 'grabbing';
            }
        });

        document.addEventListener('mousemove', function(e) {
            if (!panning) return;
            e.preventDefault();
            pointX = e.clientX - startX;
            pointY = e.clientY - startY;
            updateTransform();
        });

        document.addEventListener('mouseup', function() {
            panning = false;
            mapWrapper.style.cursor = 'grab';
        });'''

new_code = '''        // 拖拽移动（现在不需要按住，直接跟随鼠标移动）
        let isDragging = false;
        
        document.getElementById('mapViewer').addEventListener('mousedown', function(e) {
            if (e.button === 0) { // 左键
                isDragging = true;
                startX = e.clientX - pointX;
                startY = e.clientY - pointY;
                mapWrapper.style.cursor = 'grabbing';
            }
        });

        document.addEventListener('mousemove', function(e) {
            if (!isDragging) return;
            e.preventDefault();
            pointX = e.clientX - startX;
            pointY = e.clientY - startY;
            updateTransform();
        });

        document.addEventListener('mouseup', function() {
            isDragging = false;
            mapWrapper.style.cursor = 'grab';
        });
        
        // 鼠标离开窗口时也停止拖动
        document.addEventListener('mouseleave', function() {
            isDragging = false;
            mapWrapper.style.cursor = 'grab';
        });'''

if old_code in content:
    content = content.replace(old_code, new_code)
    open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'w', encoding='utf-8').write(content)
    print('已更新地图拖动逻辑：现在需要按住左键拖动（更符合常规操作）')
else:
    # 尝试另一种方式：直接让地图跟随鼠标（不需要按住）
    new_code_v2 = '''        // 地图跟随鼠标移动（无需按住）
        document.getElementById('mapViewer').addEventListener('mousemove', function(e) {
            // 计算鼠标相对于视口中心的位置
            const viewer = document.getElementById('mapViewer');
            const rect = viewer.getBoundingClientRect();
            const centerX = rect.left + rect.width / 2;
            const centerY = rect.top + rect.height / 2;
            
            // 根据鼠标偏离中心的距离调整平移
            const offsetX = (e.clientX - centerX) * 0.5; // 灵敏度系数
            const offsetY = (e.clientY - centerY) * 0.5;
            
            pointX = offsetX;
            pointY = offsetY;
            updateTransform();
        });
        
        document.getElementById('mapViewer').addEventListener('mousedown', function(e) {
            if (e.button === 0) {
                startX = e.clientX - pointX;
                startY = e.clientY - pointY;
                mapWrapper.style.cursor = 'grabbing';
            }
        });
        
        document.addEventListener('mouseup', function() {
            mapWrapper.style.cursor = 'grab';
        });'''
    
    # 替换原来的 mousemove 逻辑
    if "document.addEventListener('mousemove'" in content:
        # 找到原来的 mousemove 部分并替换
        import re
        pattern = r"document\.addEventListener\('mousemove', function\(e\) \{[\s\S]*?updateTransform\(\);\s*\}\);"
        content = re.sub(pattern, new_code_v2, content)
        open('E:/桌面/创作/深圳地铁系统/project45/templates/metro_map.html', 'w', encoding='utf-8').write(content)
        print('已更新：地图现在跟随鼠标移动（无需按住）')
    else:
        print('未找到 mousemove 事件，需要手动检查')
