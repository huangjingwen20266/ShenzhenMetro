# -*- coding: utf-8 -*-
import re

content = open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'r', encoding='utf-8').read()

# 检查是否还有搜索框
if 'start-station' not in content:
    print('搜索框确实被删除了，需要恢复')
    
    # 重建搜索区域
    search_section = '''    <!-- 搜索区域 -->
    <div class="panel-section">
        <h2>路线查询</h2>
        <div class="input-group">
            <label for="start-station">起始站</label>
            <div class="input-wrapper">
                <input type="text" id="start-station" placeholder="例如：碧海湾" autocomplete="off">
                <div class="suggestions" id="start-suggestions"></div>
            </div>
        </div>
        <div class="input-group">
            <label for="end-station">终点站</label>
            <div class="input-wrapper">
                <input type="text" id="end-station" placeholder="例如：南光" autocomplete="off">
                <div class="suggestions" id="end-suggestions"></div>
            </div>
        </div>
        <div class="button-group">
            <button class="btn btn-primary" onclick="searchRoute()">
                查询路线
            </button>
            <button class="btn btn-secondary" onclick="swapStations()">
                交换站点
            </button>
        </div>
    </div>'''
    
    # 找到快捷路线的位置，在之前插入搜索区域
    if '<!-- 快捷路线 -->' in content:
        content = content.replace('<!-- 快捷路线 -->', search_section + '\n\n    <!-- 快捷路线 -->')
        print('已恢复搜索区域')
    else:
        print('错误：找不到快捷路线注释')
else:
    print('搜索框还在，不需要恢复')

open('E:/桌面/创作/深圳地铁系统/project45/templates/index.html', 'w', encoding='utf-8').write(content)
