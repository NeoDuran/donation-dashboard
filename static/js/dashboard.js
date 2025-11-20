// ============================================
// 전역 변수
// ============================================

let monthlyChart = null; // Chart.js 인스턴스를 저장할 변수

// ============================================
// 데이터 로드 함수들
// ============================================

/**
 * 총 누적 기부금을 API에서 가져와서 화면에 표시
 */
async function loadTotalAmount() {
    try {
        const response = await fetch('/api/total');
        const data = await response.json();

        // 금액을 천 단위 콤마로 포맷팅
        const formattedAmount = data.total.toLocaleString('ko-KR');
        document.getElementById('totalAmount').textContent = `₩ ${formattedAmount}`;
    } catch (error) {
        console.error('총 누적 금액 로드 실패:', error);
        document.getElementById('totalAmount').textContent = '로드 실패';
    }
}

/**
 * 월별 기부 추이 데이터를 API에서 가져와서 그래프로 표시
 */
async function loadMonthlyChart() {
    try {
        const response = await fetch('/api/monthly');
        const data = await response.json();

        // API 응답 형식: {"monthly": [{"month": "2025-11", "amount": 100000}, ...]}
        // labels와 data 배열로 변환
        const labels = data.monthly.map(item => item.month);
        const amounts = data.monthly.map(item => item.amount);

        // 기존 차트가 있으면 삭제 (업데이트 시 중복 방지)
        if (monthlyChart) {
            monthlyChart.destroy();
        }

        // Canvas 요소 가져오기
        const ctx = document.getElementById('monthlyChart').getContext('2d');

        // 다채로운 그라데이션 색상 배열
        const gradientColors = [
            'rgba(102, 126, 234, 0.9)',  // 보라
            'rgba(237, 100, 166, 0.9)',  // 핑크
            'rgba(255, 119, 82, 0.9)',   // 코랄
            'rgba(35, 213, 171, 0.9)',   // 청록
            'rgba(35, 166, 213, 0.9)',   // 블루
            'rgba(240, 147, 251, 0.9)',  // 라벤더
            'rgba(254, 165, 101, 0.9)',  // 오렌지
            'rgba(161, 240, 69, 0.9)',   // 라임
            'rgba(255, 107, 107, 0.9)',  // 레드
            'rgba(72, 219, 251, 0.9)',   // 스카이
            'rgba(255, 195, 18, 0.9)',   // 골드
            'rgba(103, 230, 220, 0.9)'   // 민트
        ];

        // Chart.js로 막대 그래프 생성
        monthlyChart = new Chart(ctx, {
            type: 'bar', // 막대 그래프
            data: {
                labels: labels, // 월 레이블 (예: ['2024-01', '2024-02'])
                datasets: [{
                    label: '월별 기부금 (원)',
                    data: amounts, // 각 월의 기부금액
                    backgroundColor: gradientColors, // 다채로운 색상
                    borderColor: gradientColors.map(c => c.replace('0.9', '1')),
                    borderWidth: 2,
                    borderRadius: 10
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        padding: 12,
                        cornerRadius: 8,
                        titleFont: {
                            size: 14,
                            weight: 'bold'
                        },
                        bodyFont: {
                            size: 13
                        },
                        callbacks: {
                            label: function(context) {
                                return '기부금: ₩ ' + context.parsed.y.toLocaleString('ko-KR');
                            }
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            color: '#2d3748',
                            font: {
                                size: 12,
                                weight: '500'
                            },
                            callback: function(value) {
                                // 정수로 표시
                                if (value % 1 === 0) {
                                    return '₩ ' + value.toLocaleString('ko-KR');
                                }
                                return '';
                            }
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.2)',
                            drawBorder: false
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        },
                        ticks: {
                            color: '#2d3748',
                            font: {
                                size: 12,
                                weight: '600'
                            }
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('월별 차트 로드 실패:', error);
    }
}

/**
 * 최근 기부 내역 데이터를 API에서 가져와서 테이블에 표시
 */
async function loadRecentDonations() {
    try {
        const response = await fetch('/api/recent');
        const data = await response.json();

        // API 응답 형식: {"recent": [{"date": "2025-11-03", "name": "강O찬", "amount": 20000}, ...]}
        const tableBody = document.getElementById('recentTableBody');
        const titleElement = document.getElementById('recentTitle');

        // 기존 테이블 내용 초기화
        tableBody.innerHTML = '';

        // 데이터가 없는 경우
        if (!data.recent || data.recent.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="3" class="loading">데이터가 없습니다.</td></tr>';
            titleElement.textContent = '최근 기부 내역';
            return;
        }

        // 제목에 실제 데이터 개수 표시
        const count = data.recent.length;
        titleElement.textContent = `최근 기부 내역 (최근 ${count}개)`;

        // 각 기부 내역을 테이블 행으로 추가
        data.recent.forEach(donation => {
            const row = document.createElement('tr');

            // 날짜
            const dateCell = document.createElement('td');
            dateCell.textContent = donation.date;
            row.appendChild(dateCell);

            // 이름 (서버에서 익명 처리됨)
            const nameCell = document.createElement('td');
            nameCell.textContent = donation.name;
            row.appendChild(nameCell);

            // 금액 (천 단위 콤마 포맷팅)
            const amountCell = document.createElement('td');
            amountCell.textContent = '₩ ' + donation.amount.toLocaleString('ko-KR');
            row.appendChild(amountCell);

            tableBody.appendChild(row);
        });
    } catch (error) {
        console.error('최근 기부 내역 로드 실패:', error);
        document.getElementById('recentTableBody').innerHTML =
            '<tr><td colspan="3" class="loading">로드 실패</td></tr>';
    }
}

/**
 * 마지막 업데이트 시간을 현재 시간으로 갱신
 */
function updateLastUpdateTime() {
    const now = new Date();
    const timeString = now.toLocaleString('ko-KR', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
    document.getElementById('lastUpdate').textContent = timeString;
}

/**
 * 모든 데이터를 새로고침하는 함수
 */
async function refreshAllData() {
    console.log('데이터 새로고침 시작...');
    await loadTotalAmount();
    await loadMonthlyChart();
    await loadRecentDonations();
    updateLastUpdateTime();
    console.log('데이터 새로고침 완료!');
}

// ============================================
// 초기화 및 자동 새로고침 설정
// ============================================

// 페이지 로드 시 실행
document.addEventListener('DOMContentLoaded', function() {
    console.log('대시보드 초기화 중...');

    // 초기 데이터 로드
    refreshAllData();

    // 30초마다 자동 새로고침 (30000ms = 30초)
    setInterval(refreshAllData, 30000);

    console.log('자동 새로고침 활성화 (30초 간격)');
});
