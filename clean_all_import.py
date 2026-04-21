# -*- coding: utf-8 -*-
import re

content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 删除所有包含 "导入" 的 panel-section 块
# 匹配 <div class="panel-section"> ... 导入 ... </div>
pattern = r'<div class="panel-section">[\s\S]*?导入[\s\S]*?</div>\s*\n*'

content = re.sub(pattern, '', content)

# 再次检查
if '导入' in content:
    print('警告：仍有导入相关文字残留')
    # 打印包含"导入"的行
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if '导入' in line:
            print(f'Line {i+1}: {line[:80]}')
else:
    print('Success: 所有导入相关文字已清除')

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
