# -*- coding: utf-8 -*-
import re

content = open('E:/桌面/创作/深圳地铁系统/project45/static/js/script.js', 'r', encoding='utf-8').read()

# 更新 displayPath 函数
old_func = r'function displayPath\(result\) \{[\s\S]*?pathContainer\.appendChild\(pathDiv\);\s*\}'

new_func = '''function displayPath(result) {
    const pathContainer = document.getElementById('path-result');
    if (!pathContainer) return;

    // 清空之前的内容
    pathContainer.innerHTML = '';

    // 显示统计信息
    const statsDiv = document.createElement('div');
    statsDiv.className = 'stats';
    statsDiv.innerHTML = `
        <div class="stat-card">
            <div class="number">${result.stations_count || 0}</div>
            <div class="label">途经站数</div>
        </div>
        <div class="stat-card">
            <div class="number">${result.transfer_count || 0}</div>
            <div class="label">换乘次数</div>
        </div>
        <div class="stat-card">
            <div class="number">${Math.round((result.stations_count || 0) * 2.5)}</div>
            <div class="label">预计时间 (分钟)</div>
        </div>
    `;
    pathContainer.appendChild(statsDiv);

    // 显示路径
    const pathDiv = document.createElement('div');
    pathDiv.className = 'path-container';
    
    if (result.path && result.path.length > 0) {
        result.path.forEach((station, index) => {
            const stationDiv = document.createElement('div');
            stationDiv.className = station.type === 'transfer' ? 'path-item transfer' : 'path-item';
            
            // 添加序号
            const stepNum = index + 1;
            const step = document.createElement('span');
            step.style.cssText = 'margin-right: 15px; background: #4dabf7; color: white; width: 30px; height: 30px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-weight: bold;';
            step.textContent = stepNum;
            
            // 设置不同样式
            if (index === 0) {
                step.style.background = '#40c057';
            } else if (index === result.path.length - 1) {
                step.style.background = '#fa5252';
            } else if (station.type === 'transfer') {
                step.style.background = '#ffc107';
                stationDiv.style.borderLeftColor = '#ffc107';
                stationDiv.style.background = 'rgba(255, 193, 7, 0.2)';
            }
            
            stationDiv.appendChild(step);
            
            const textSpan = document.createElement('span');
            
            // 格式化显示
            const stationName = station.station || '未知';
            if (index === 0) {
                textSpan.innerHTML = `<span style="color: #40c057">起点:</span> ${stationName}`;
            } else if (index === result.path.length - 1) {
                textSpan.innerHTML = `<span style="color: #fa5252">终点:</span> ${stationName}`;
            } else {
                let lineInfo = '';
                if (station.line) {
                    lineInfo = ` <small style="color: ${station.color || '#95a5a6'}">(${station.line})</small>`;
                }
                let dirInfo = '';
                if (station.direction) {
                    dirInfo = ` <small style="color: ${station.direction_color || '#95a5a6'}">→${station.direction}</small>`;
                }
                textSpan.innerHTML = `${stationName}${lineInfo}${dirInfo}`;
            }
            
            stationDiv.appendChild(textSpan);
            pathDiv.appendChild(stationDiv);
        });
    } else {
        pathDiv.innerHTML = '<div class="empty-state"><p>未找到路径</p></div>';
    }
    
    pathContainer.appendChild(pathDiv);
}'''

content = re.sub(old_func, new_func, content)

open('E:/桌面/创作/深圳地铁系统/project45/static/js/script.js', 'w', encoding='utf-8').write(content)
print('已更新 displayPath 函数')
