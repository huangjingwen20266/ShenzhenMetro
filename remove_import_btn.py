# -*- coding: utf-8 -*-
import re

content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 删除导入按钮部分
pattern = r'<div class="panel-section">\s*<a href="/project45/import" class="btn"[^>]*>📥 导入线路数据</a>\s*</div>\s*\n*'

content = re.sub(pattern, '', content)

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
print('已从主页面移除导入按钮')
