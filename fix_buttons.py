# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 删除重复的地图按钮
import re
pattern = r'<div class="panel-section">\s*<a href="/project45/map" class="btn" style="display: block; text-align: center; background: rgba\(77,171,247,0.2\); border: 2px solid #4dabf7; color: #4dabf7; padding: 15px; border-radius: 8px; text-decoration: none; font-size: 16px;">\s*🗺️ 查看地铁地图（支持缩放）\s*</a>\s*</div>\s*<div class="panel-section">\s*<a href="/project45/map" class="btn" style="display: block; text-align: center; background: rgba\(77,171,247,0.2\); border: 2px solid #4dabf7; color: #4dabf7; padding: 15px; border-radius: 8px; text-decoration: none; font-size: 16px;">\s*🗺️ 查看地铁地图（支持缩放）\s*</a>\s*</div>'

replacement = '''<div class="panel-section">
        <a href="/project45/map" class="btn" style="display: block; text-align: center; background: rgba(77,171,247,0.2); border: 2px solid #4dabf7; color: #4dabf7; padding: 15px; border-radius: 8px; text-decoration: none; font-size: 16px;">
            🗺️ 查看地铁地图（支持缩放）
        </a>
    </div>

    <div class="panel-section">
        <button class="btn" onclick="importBackupData()" style="display: block; text-align: center; background: rgba(64, 192, 87, 0.2); border: 2px solid #40c057; color: #40c057; padding: 15px; border-radius: 8px; font-size: 16px; cursor: pointer;">
            📥 一键导入备份数据
        </button>
    </div>'''

content = re.sub(pattern, replacement, content)

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
print('修复完成：删除重复按钮，添加导入按钮')
