# -*- coding: utf-8 -*-
content = open('E:/桌面/创作/深圳地铁系统/project45/templates/directions.html', 'r', encoding='utf-8').read()

# 替换特殊线路配置部分
old_section = '''<div class="config-section">
                <h2>特殊线路配置</h2>
                <div class="special-line">
                    <h3>2 号线/8 号线 合并运营</h3>
                    <p style="color: #a9c1ff; margin-top: 10px;">
                        说明：2 号线和 8 号线为同一条线路，贯通运营<br>
                        起点：赤湾<br>
                        终点：小梅沙<br>
                        状态：✅ 已启用
                    </p>
                </div>'''

new_section = '''<div class="config-section">
                <h2>特殊线路配置</h2>
                {% if co_lines %}
                    {% for co_line in co_lines %}
                    <div class="special-line">
                        <h3>{{ co_line.name }}</h3>
                        <p style="color: #a9c1ff; margin-top: 10px;">
                            说明：{{ co_line.description or '多条线路共用路段' }}<br>
                            涉及线路：{{ co_line.lines | join('、') }}<br>
                            共线段：{{ co_line.start_station }} → {{ co_line.end_station }}<br>
                            状态：✅ 已启用
                        </p>
                    </div>
                    {% endfor %}
                {% else %}
                    <div class="special-line">
                        <h3>暂无特殊线路配置</h3>
                        <p style="color: #a9c1ff; margin-top: 10px;">
                            点击"前往共线配置"添加特殊线路配置
                        </p>
                    </div>
                {% endif %}'''

content = content.replace(old_section, new_section)

open('E:/桌面/创作/深圳地铁系统/project45/templates/directions.html', 'w', encoding='utf-8').write(content)
print('已更新特殊线路配置显示')
