# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()
new_div = '''<div class="panel-section">
        <a href="/project45/map" class="btn" style="display: block; text-align: center; background: rgba(77,171,247,0.2); border: 2px solid #4dabf7; color: #4dabf7; padding: 15px; border-radius: 8px; text-decoration: none; font-size: 16px;">
            🗺️ 查看地铁地图（支持缩放）
        </a>
    </div>'''

if '<!-- 管理入口 -->' in content:
    content = content.replace('<!-- 管理入口 -->', new_div + '\n\n    <!-- 管理入口 -->')
    open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
    print('成功添加地图查看按钮')
else:
    print('未找到管理入口注释')
