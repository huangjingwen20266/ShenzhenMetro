// 地铁路径规划系统 - JavaScript

let metroData = {};

// 页面加载完成
document.addEventListener('DOMContentLoaded', function() {
    console.log('地铁路径规划系统已加载');
    
    // 加载地铁数据
    loadMetroData();
    
    // 设置输入提示
    setupInputSuggestions();
});

// 加载地铁数据
async function loadMetroData() {
    try {
        showLoading('加载地铁数据中...');
        
        // 加载线路数据
        const linesResponse = await fetch('/project45/api/lines');
        const linesData = await linesResponse.json();
        
        // 加载站点数据
        const stationsResponse = await fetch('/project45/api/stations');
        const stationsData = await stationsResponse.json();
        
        if (linesData.success && stationsData.success) {
            metroData = {
                lines: linesData.lines,
                stations: stationsData.stations
            };
            
            console.log('地铁数据加载成功');
            hideLoading();
            
        } else {
            throw new Error('数据加载失败');
        }
        
    } catch (error) {
        console.error('加载数据失败:', error);
        showError('加载数据失败，请刷新页面');
        hideLoading();
    }
}

// 搜索路线
async function searchRoute() {
    const start = document.getElementById('start-station').value.trim();
    const end = document.getElementById('end-station').value.trim();
    
    // 验证输入
    if (!start || !end) {
        showError('请输入起始站和终点站');
        highlightInvalidInputs();
        return;
    }
    
    if (start === end) {
        showError('起始站和终点站不能相同');
        return;
    }
    
    // 显示加载状态
    showLoading('正在计算最优路线...');
    
    try {
        const response = await fetch(`/project45/search?start=${encodeURIComponent(start)}&end=${encodeURIComponent(end)}`);
        const result = await response.json();
        
        hideLoading();
        
        if (result.success) {
            displayPath(result);
            showSuccess('路线查询成功！');
        } else {
            showError(result.error);
        }
        
    } catch (error) {
        hideLoading();
        showError('网络错误，请稍后重试');
        console.error('搜索错误:', error);
    }
}

// 显示路径
function displayPath(result) {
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
}

// 交换站点
function swapStations() {
    const startInput = document.getElementById('start-station');
    const endInput = document.getElementById('end-station');
    
    const temp = startInput.value;
    startInput.value = endInput.value;
    endInput.value = temp;
}

// 设置示例路线
function setExample(start, end) {
    document.getElementById('start-station').value = start;
    document.getElementById('end-station').value = end;
}

// 设置输入提示
function setupInputSuggestions() {
    const startInput = document.getElementById('start-station');
    const endInput = document.getElementById('end-station');
    
    if (!startInput || !endInput) return;
    
    [startInput, endInput].forEach(input => {
        input.addEventListener('input', function() {
            showSuggestions(this);
        });
        
        input.addEventListener('focus', function() {
            if (!this.value) {
                showAllStations(this);
            }
        });
        
        input.addEventListener('blur', function() {
            setTimeout(() => {
                const suggestions = this.nextElementSibling;
                if (suggestions && suggestions.classList.contains('suggestions')) {
                    suggestions.style.display = 'none';
                }
            }, 200);
        });
        
        // 键盘事件
        input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                searchRoute();
            }
        });
    });
}

// 显示建议
function showSuggestions(input) {
    const value = input.value.trim().toLowerCase();
    const suggestions = input.nextElementSibling;
    
    if (!value || !suggestions || !metroData.stations) {
        if (suggestions) suggestions.style.display = 'none';
        return;
    }
    
    // 筛选匹配的站点
    const matches = metroData.stations.filter(station => 
        station.toLowerCase().includes(value)
    ).slice(0, 10);
    
    if (matches.length > 0) {
        suggestions.innerHTML = matches.map(station => 
            `<div class="suggestion-item" onclick="selectStation('${input.id}', '${station}')">
                ${station}
            </div>`
        ).join('');
        suggestions.style.display = 'block';
    } else {
        suggestions.innerHTML = '<div class="suggestion-item">无匹配站点</div>';
        suggestions.style.display = 'block';
    }
}

// 显示所有站点
function showAllStations(input) {
    const suggestions = input.nextElementSibling;
    
    if (!suggestions || !metroData.stations) return;
    
    const stations = metroData.stations.slice(0, 15);
    
    suggestions.innerHTML = stations.map(station => 
        `<div class="suggestion-item" onclick="selectStation('${input.id}', '${station}')">
            ${station}
        </div>`
    ).join('');
    suggestions.style.display = 'block';
}

// 选择站点
function selectStation(inputId, station) {
    const input = document.getElementById(inputId);
    const suggestions = input.nextElementSibling;
    
    if (input) {
        input.value = station;
    }
    
    if (suggestions) {
        suggestions.style.display = 'none';
    }
}

// 显示加载状态
function showLoading(message) {
    const loading = document.getElementById('loading');
    if (loading) {
        loading.style.display = 'block';
        const messageEl = loading.querySelector('p');
        if (messageEl && message) {
            messageEl.textContent = message;
        }
    }
    
    // 隐藏其他消息
    hideMessage('error-message');
    hideMessage('success-message');
}

// 隐藏加载状态
function hideLoading() {
    const loading = document.getElementById('loading');
    if (loading) {
        loading.style.display = 'none';
    }
}

// 显示错误
function showError(message) {
    const errorDiv = document.getElementById('error-message');
    if (errorDiv) {
        errorDiv.innerHTML = message;
        errorDiv.style.display = 'block';
        
        setTimeout(() => {
            errorDiv.style.display = 'none';
        }, 5000);
    }
}

// 显示成功消息
function showSuccess(message) {
    const successDiv = document.getElementById('success-message');
    if (successDiv) {
        successDiv.innerHTML = message;
        successDiv.style.display = 'block';
        
        setTimeout(() => {
            successDiv.style.display = 'none';
        }, 3000);
    }
}

// 隐藏消息
function hideMessage(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.style.display = 'none';
    }
}

// 高亮无效输入
function highlightInvalidInputs() {
    const inputs = ['start-station', 'end-station'];
    
    inputs.forEach(id => {
        const input = document.getElementById(id);
        if (input && !input.value.trim()) {
            input.style.borderColor = '#fa5252';
            
            setTimeout(() => {
                input.style.borderColor = '';
            }, 2000);
        }
    });
}

// 全局导出函数
window.searchRoute = searchRoute;
window.swapStations = swapStations;
window.setExample = setExample;
window.selectStation = selectStation;

// 一键导入备份数据
async function importBackupData() {
    if (!confirm('确定要导入备份数据吗？这将覆盖当前的线路和历史记录。')) {
        return;
    }
    
    showLoading('正在导入备份数据...');
    
    try {
        const response = await fetch('/project45/api/import-backup', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const result = await response.json();
        hideLoading();
        
        if (result.success) {
            showSuccess(result.message);
            // 重新加载数据
            await loadMetroData();
            // 刷新页面统计
            setTimeout(() => {
                location.reload();
            }, 1500);
        } else {
            showError(result.message);
        }
    } catch (error) {
        hideLoading();
        showError('导入失败：' + error.message);
        console.error('导入错误:', error);
    }
}