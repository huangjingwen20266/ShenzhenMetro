# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 查找并删除包含 /project45/import 的整个 div 块
lines = content.split('\n')
new_lines = []
skip_next = False

for i, line in enumerate(lines):
    if '/project45/import' in line and 'class="btn"' in line:
        # 跳过这个按钮所在的整个 div 块
        # 向前找 <div class="panel-section">
        # 向后找 </div>
        continue
    elif skip_next:
        if '</div>' in line:
            skip_next = False
        continue
    else:
        new_lines.append(line)

# 再次清理可能残留的空 div
content = '\n'.join(new_lines)
content = content.replace('<div class="panel-section">\n</div>', '')
content = content.replace('<div class="panel-section">  \n</div>', '')

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
print('已彻底删除导入按钮')
