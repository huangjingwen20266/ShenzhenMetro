# -*- coding: utf-8 -*-
import re

content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 将导入按钮改为链接到导入页面
old_button = r'<button class="btn" onclick="importBackupData\(\)" style="[^"]*">[^<]*一键导入备份数据[^<]*</button>'
new_button = '<a href="/project45/import" class="btn" style="display: block; text-align: center; background: rgba(64, 192, 87, 0.2); border: 2px solid #40c057; color: #40c057; padding: 15px; border-radius: 8px; text-decoration: none; font-size: 16px;">\n            📥 导入线路数据\n        </a>'

content = re.sub(old_button, new_button, content)

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
print('已更新导入按钮链接')
