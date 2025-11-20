# -*- coding: utf-8 -*-
"""
기부금 대시보드 Flask 애플리케이션
Google Sheets 데이터를 기반으로 기부금 현황을 시각화합니다.
"""

from flask import Flask, render_template, jsonify
from flask_cors import CORS
from datetime import datetime
import sheets_client  # Google Sheets 연동 모듈

# Flask 앱 초기화
app = Flask(__name__)

# CORS 설정 (프론트엔드에서 API 호출 허용)
CORS(app)

# 앱 환경 설정
app.config['JSON_AS_ASCII'] = False  # 한글 JSON 응답을 위한 설정


# ============================================
# 유틸리티 함수
# ============================================

def anonymize_name(name):
    """
    기부자 이름을 익명 처리합니다.
    예: 홍길동 -> 홍O동, 김철수 -> 김O수, 박영 -> 박O

    Args:
        name (str): 원본 이름

    Returns:
        str: 익명 처리된 이름
    """
    if not name or len(name) == 0:
        return "익명"

    if len(name) == 1:
        return "O"
    elif len(name) == 2:
        return name[0] + "O"
    else:
        # 3글자 이상: 첫 글자 + O * (중간글자들) + 마지막 글자
        middle_length = len(name) - 2
        return name[0] + ("O" * middle_length) + name[-1]


# ============================================
# 메인 페이지 라우트
# ============================================

@app.route('/')
def dashboard():
    """
    대시보드 메인 페이지를 렌더링합니다.
    """
    return render_template('dashboard.html')


# ============================================
# API 엔드포인트
# ============================================

@app.route('/api/total')
def get_total():
    """
    총 누적 기부금액을 반환합니다.

    Returns:
        JSON: {"total": 누적금액}
    """
    try:
        # Google Sheets에서 총 누적 금액 가져오기
        total = sheets_client.get_total_amount()
        return jsonify({'total': total})
    except Exception as e:
        # 에러 발생 시 0 반환
        print(f"[ERROR] /api/total 에러: {e}")
        return jsonify({'total': 0, 'error': str(e)}), 500


@app.route('/api/monthly')
def get_monthly():
    """
    월별 기부금 추이 데이터를 반환합니다.
    최근 12개월 데이터를 반환합니다.

    Returns:
        JSON: {"monthly": [{"month": "2024-11", "amount": 180000}, ...]}
    """
    try:
        # Google Sheets에서 월별 요약 데이터 가져오기
        summary = sheets_client.get_monthly_summary()

        # 형식 변환: labels + data -> month + amount 객체 배열
        monthly_list = []
        for i, month in enumerate(summary['labels']):
            monthly_list.append({
                'month': month,
                'amount': summary['data'][i]
            })

        # 최근 12개월만 반환
        monthly_list = monthly_list[-12:] if len(monthly_list) > 12 else monthly_list

        return jsonify({'monthly': monthly_list})
    except Exception as e:
        # 에러 발생 시 빈 배열 반환
        print(f"[ERROR] /api/monthly 에러: {e}")
        return jsonify({'monthly': [], 'error': str(e)}), 500


@app.route('/api/recent')
def get_recent():
    """
    최근 10개 기부 내역을 반환합니다.
    이름은 익명 처리됩니다.

    Returns:
        JSON: {"recent": [{"date": "2024-11-08", "name": "홍O동", "amount": 100000}, ...]}
    """
    try:
        # Google Sheets에서 최근 10개 기부 내역 가져오기
        donations = sheets_client.get_recent_donations(limit=10)

        # 이름 익명 처리
        for donation in donations:
            donation['name'] = anonymize_name(donation['name'])

        return jsonify({'recent': donations})
    except Exception as e:
        # 에러 발생 시 빈 배열 반환
        print(f"[ERROR] /api/recent 에러: {e}")
        return jsonify({'recent': [], 'error': str(e)}), 500


# ============================================
# 애플리케이션 실행
# ============================================

if __name__ == '__main__':
    # 개발 서버 실행
    # debug=True: 코드 변경 시 자동 재시작 및 디버그 모드 활성화
    # host='0.0.0.0': 외부 접속 허용 (로컬에서만 테스트 시 '127.0.0.1' 사용 권장)
    # port=5000: 포트 번호
    app.run(debug=True, host='127.0.0.1', port=5000)
