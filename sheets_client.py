# -*- coding: utf-8 -*-
"""
Google Sheets 연동 모듈
gspread 라이브러리를 사용하여 Google Sheets 데이터를 읽어옵니다.
"""

import os
import json
import gspread
from google.oauth2.service_account import Credentials
from dotenv import load_dotenv
from datetime import datetime

# 환경 변수 로드
load_dotenv()

# Google Sheets API 스코프 설정
SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets.readonly',  # Sheets 읽기 권한
    'https://www.googleapis.com/auth/drive.readonly'  # Drive 읽기 권한
]

# 전역 변수로 클라이언트 저장 (재사용)
_client = None
_worksheet = None


def get_sheets_client():
    """
    Google Sheets 클라이언트를 생성하고 반환합니다.

    Returns:
        gspread.Client: gspread 클라이언트 객체

    Raises:
        FileNotFoundError: credentials 파일을 찾을 수 없을 때
        Exception: 인증 실패 시
    """
    global _client

    # 이미 클라이언트가 생성되어 있으면 재사용
    if _client:
        return _client

    try:
        # 환경 변수에서 JSON 직접 가져오기 (Render 배포용)
        creds_json = os.getenv('GOOGLE_CREDENTIALS_JSON')

        if creds_json:
            # JSON 문자열을 딕셔너리로 파싱
            credentials_info = json.loads(creds_json)
            credentials = Credentials.from_service_account_info(
                credentials_info,
                scopes=SCOPES
            )
            print(f"[OK] Google Sheets 클라이언트 생성 성공 (환경 변수 JSON)")
        else:
            # 환경 변수에서 credentials 파일 경로 가져오기 (로컬 개발용)
            creds_file = os.getenv('GOOGLE_CREDENTIALS_FILE')

            if not creds_file:
                raise ValueError("환경 변수에 GOOGLE_CREDENTIALS_JSON 또는 GOOGLE_CREDENTIALS_FILE이 설정되지 않았습니다.")

            # credentials 파일 존재 확인
            if not os.path.exists(creds_file):
                raise FileNotFoundError(f"Credentials 파일을 찾을 수 없습니다: {creds_file}")

            # Service Account 인증 정보 로드
            credentials = Credentials.from_service_account_file(
                creds_file,
                scopes=SCOPES
            )
            print(f"[OK] Google Sheets 클라이언트 생성 성공 (파일)")

        # gspread 클라이언트 생성
        _client = gspread.authorize(credentials)
        return _client

    except Exception as e:
        print(f"[ERROR] Google Sheets 클라이언트 생성 실패: {e}")
        raise


def get_worksheet():
    """
    Google Sheets 워크시트를 가져옵니다.

    Returns:
        gspread.Worksheet: 워크시트 객체

    Raises:
        ValueError: Sheets URL이 설정되지 않았을 때
        Exception: 워크시트 접근 실패 시
    """
    global _worksheet

    # 이미 워크시트가 로드되어 있으면 재사용
    if _worksheet:
        return _worksheet

    try:
        # 클라이언트 가져오기
        client = get_sheets_client()

        # 환경 변수에서 Sheets URL 가져오기
        sheets_url = os.getenv('GOOGLE_SHEETS_URL')

        if not sheets_url:
            raise ValueError(".env 파일에 GOOGLE_SHEETS_URL이 설정되지 않았습니다.")

        # URL에서 Spreadsheet 열기
        spreadsheet = client.open_by_url(sheets_url)

        # 첫 번째 시트 가져오기 (기본 시트)
        _worksheet = spreadsheet.sheet1

        print(f"[OK] 워크시트 '{_worksheet.title}' 접근 성공")
        return _worksheet

    except Exception as e:
        print(f"[ERROR] 워크시트 접근 실패: {e}")
        raise


def get_all_donations():
    """
    모든 기부 내역을 가져옵니다.

    Returns:
        list: 기부 내역 딕셔너리 리스트
        [
            {
                'date': '2024-03-15',
                'name': '홍길동',
                'amount': 50000,
                'note': '응원합니다'
            },
            ...
        ]

    Raises:
        Exception: 데이터 읽기 실패 시
    """
    try:
        worksheet = get_worksheet()

        # 모든 레코드를 딕셔너리 리스트로 가져오기
        # 첫 번째 행을 헤더로 사용
        all_records = worksheet.get_all_records()

        donations = []
        for record in all_records:
            # 금액이 있는 행만 처리 (빈 행 제외)
            if record.get('금액'):
                try:
                    # 데이터 변환
                    donation = {
                        'date': str(record.get('날짜', '')).strip(),
                        'name': str(record.get('이름', '익명')).strip(),
                        'amount': int(str(record.get('금액', 0)).replace(',', '').strip()) if record.get('금액') else 0,
                        'note': str(record.get('비고', '')).strip()
                    }

                    # 금액이 0보다 큰 경우만 추가
                    if donation['amount'] > 0:
                        donations.append(donation)

                except (ValueError, TypeError) as e:
                    print(f"[WARN] 데이터 변환 오류 (건너뜀): {record}, 에러: {e}")
                    continue

        print(f"[OK] 총 {len(donations)}개의 기부 내역을 가져왔습니다.")
        return donations

    except Exception as e:
        print(f"[ERROR] 기부 내역 가져오기 실패: {e}")
        raise


def get_total_amount():
    """
    총 누적 기부금액을 계산합니다.

    Returns:
        int: 총 누적 금액
    """
    try:
        donations = get_all_donations()
        total = sum(d['amount'] for d in donations)
        return total
    except Exception as e:
        print(f"[ERROR] 총 금액 계산 실패: {e}")
        return 0


def get_monthly_summary():
    """
    월별 기부금 합계를 계산합니다.

    Returns:
        dict: {
            'labels': ['2024-01', '2024-02', ...],
            'data': [500000, 600000, ...]
        }
    """
    try:
        donations = get_all_donations()

        # 월별로 그룹화
        monthly_data = {}

        for donation in donations:
            date_str = donation['date']

            # 날짜 파싱 시도
            try:
                # 여러 날짜 형식 지원
                if '/' in date_str:
                    # 2024/03/15 형식
                    parts = date_str.split('/')
                    if len(parts) >= 2:
                        year_month = f"{parts[0]}-{parts[1].zfill(2)}"
                elif '-' in date_str:
                    # 2024-03-15 형식
                    parts = date_str.split('-')
                    if len(parts) >= 2:
                        year_month = f"{parts[0]}-{parts[1].zfill(2)}"
                else:
                    # 20240315 형식
                    if len(date_str) >= 6:
                        year_month = f"{date_str[:4]}-{date_str[4:6]}"
                    else:
                        continue

                # 월별 합계 계산
                if year_month in monthly_data:
                    monthly_data[year_month] += donation['amount']
                else:
                    monthly_data[year_month] = donation['amount']

            except Exception as e:
                print(f"[WARN] 날짜 파싱 오류 (건너뜀): {date_str}, 에러: {e}")
                continue

        # 시간순 정렬
        sorted_months = sorted(monthly_data.keys())

        result = {
            'labels': sorted_months,
            'data': [monthly_data[month] for month in sorted_months]
        }

        return result

    except Exception as e:
        print(f"[ERROR] 월별 요약 계산 실패: {e}")
        return {'labels': [], 'data': []}


def get_recent_donations(limit=10):
    """
    최근 N개의 기부 내역을 가져옵니다.

    Args:
        limit (int): 가져올 기부 내역 개수

    Returns:
        list: 최근 기부 내역 리스트 (최신순)
    """
    try:
        donations = get_all_donations()

        # 날짜순 정렬 (최신순)
        sorted_donations = sorted(
            donations,
            key=lambda x: x['date'],
            reverse=True
        )

        # 상위 N개만 반환
        return sorted_donations[:limit]

    except Exception as e:
        print(f"[ERROR] 최근 기부 내역 가져오기 실패: {e}")
        return []


def refresh_cache():
    """
    캐시된 워크시트를 새로고침합니다.
    데이터가 업데이트되었을 때 호출하세요.
    """
    global _worksheet
    _worksheet = None
    print("[REFRESH] 워크시트 캐시를 초기화했습니다.")
