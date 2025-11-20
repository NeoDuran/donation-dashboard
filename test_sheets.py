# -*- coding: utf-8 -*-
"""
Google Sheets 연동 테스트 스크립트
sheets_client.py의 기능을 테스트합니다.
"""

from sheets_client import (
    get_all_donations,
    get_total_amount,
    get_monthly_summary,
    get_recent_donations
)


def print_separator(title=""):
    """구분선 출력"""
    print("\n" + "=" * 60)
    if title:
        print(f"  {title}")
        print("=" * 60)


def test_connection():
    """Google Sheets 연결 테스트"""
    print_separator("[연결] Google Sheets 연결 테스트")

    try:
        # 모든 기부 내역 가져오기
        donations = get_all_donations()

        if donations:
            print(f"[OK] 연결 성공!")
            print(f"[데이터] 총 {len(donations)}개의 기부 내역이 있습니다.")
            return True
        else:
            print("[경고] 연결은 되었지만 데이터가 없습니다.")
            print("   Google Sheets에 데이터를 입력했는지 확인하세요.")
            return False

    except Exception as e:
        print(f"[실패] 연결 실패!")
        print(f"   에러: {e}")
        print("\n[확인] 확인 사항:")
        print("   1. .env 파일에 GOOGLE_CREDENTIALS_FILE과 GOOGLE_SHEETS_URL이 설정되었는지")
        print("   2. credentials JSON 파일이 프로젝트 폴더에 있는지")
        print("   3. Google Sheets를 Service Account 이메일과 공유했는지")
        return False


def test_all_donations():
    """모든 기부 내역 조회 테스트"""
    print_separator("[데이터] 모든 기부 내역 조회 테스트")

    try:
        donations = get_all_donations()

        if not donations:
            print("[경고] 기부 내역이 없습니다.")
            return

        print(f"총 {len(donations)}개의 기부 내역:\n")

        for i, donation in enumerate(donations, 1):
            print(f"{i}. 날짜: {donation['date']}")
            print(f"   이름: {donation['name']}")
            print(f"   금액: {donation['amount']:,}원")
            print(f"   비고: {donation['note']}")
            print()

    except Exception as e:
        print(f"[에러] 에러 발생: {e}")


def test_total_amount():
    """총 누적 금액 계산 테스트"""
    print_separator("[금액] 총 누적 금액 계산 테스트")

    try:
        total = get_total_amount()
        print(f"[OK] 총 누적 기부금: {total:,}원")

    except Exception as e:
        print(f"[에러] 에러 발생: {e}")


def test_monthly_summary():
    """월별 기부금 요약 테스트"""
    print_separator("[월별] 월별 기부금 요약 테스트")

    try:
        summary = get_monthly_summary()

        if not summary['labels']:
            print("[경고] 월별 데이터가 없습니다.")
            return

        print(f"총 {len(summary['labels'])}개월 데이터:\n")

        for month, amount in zip(summary['labels'], summary['data']):
            print(f"{month}: {amount:,}원")

    except Exception as e:
        print(f"[에러] 에러 발생: {e}")


def test_recent_donations():
    """최근 기부 내역 조회 테스트"""
    print_separator("[최근] 최근 10개 기부 내역 조회 테스트")

    try:
        recent = get_recent_donations(limit=10)

        if not recent:
            print("[경고] 최근 기부 내역이 없습니다.")
            return

        print(f"최근 {len(recent)}개 기부 내역:\n")

        for i, donation in enumerate(recent, 1):
            print(f"{i}. [{donation['date']}] {donation['name']} - {donation['amount']:,}원")

    except Exception as e:
        print(f"[에러] 에러 발생: {e}")


def main():
    """메인 테스트 함수"""
    print("\n" + "Google Sheets 연동 테스트 시작".center(60, "="))
    print()

    # 1. 연결 테스트
    if not test_connection():
        print("\n[실패] 연결 테스트 실패. 프로그램을 종료합니다.")
        return

    # 2. 모든 기부 내역 조회
    test_all_donations()

    # 3. 총 누적 금액
    test_total_amount()

    # 4. 월별 요약
    test_monthly_summary()

    # 5. 최근 기부 내역
    test_recent_donations()

    # 완료
    print_separator("[완료] 모든 테스트 완료")
    print("\n이제 Flask 앱에서 실제 데이터를 사용할 수 있습니다!")


if __name__ == "__main__":
    main()
