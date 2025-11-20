# 맥퀸쌤 스터디 기부금 대시보드 💝

심장병 어린이 돕기를 위한 실시간 기부금 현황 대시보드입니다.
Google Sheets의 데이터를 기반으로 기부 현황을 시각화하여 보여줍니다.

## 📋 프로젝트 개요

이 프로젝트는 맥퀸쌤 스터디에서 진행하는 기부 활동의 투명성과 참여도를 높이기 위해 제작되었습니다.
Google Sheets에 기록된 기부 데이터를 실시간으로 가져와 웹 대시보드로 시각화합니다.

## ✨ 주요 기능

- **총 누적 기부금 표시**: 전체 기부금을 한눈에 확인
- **월별 기부 추이 그래프**: 최근 12개월 기부 현황을 컬러풀한 막대 그래프로 시각화
- **최근 기부 내역**: 최근 10개 기부 내역을 테이블로 표시 (개인정보 보호를 위한 이름 익명 처리)
- **자동 새로고침**: 30초마다 자동으로 데이터 업데이트
- **반응형 디자인**: 모바일, 태블릿, 데스크톱 모든 화면 크기 지원
- **모던한 UI**: Glassmorphism 디자인과 애니메이션 그라데이션 배경

## 🛠 기술 스택

### Backend
- **Python 3.x**
- **Flask 3.0.0**: 웹 애플리케이션 프레임워크
- **gspread 6.0.0**: Google Sheets API 연동
- **python-dotenv**: 환경 변수 관리

### Frontend
- **HTML5 / CSS3**: 마크업 및 스타일링
- **JavaScript (ES6+)**: 동적 데이터 로딩
- **Chart.js 4.4.0**: 데이터 시각화

### API & Services
- **Google Sheets API**: 기부 데이터 저장소
- **Google Service Account**: API 인증

## 📁 프로젝트 구조

```
donation_dashboard/
├── app.py                          # Flask 메인 애플리케이션
├── sheets_client.py                # Google Sheets 연동 모듈
├── requirements.txt                # Python 패키지 의존성
├── .env                            # 환경 변수 설정 (Git 제외)
├── .gitignore                      # Git 제외 파일 목록
├── donation-dashboard-xxx.json    # Google Service Account 키 (Git 제외)
├── README.md                       # 프로젝트 문서
├── render.yaml                     # Render 배포 설정
├── DEPLOYMENT.md                   # 배포 가이드
├── DEPLOYMENT_CHECKLIST.md         # 배포 전 체크리스트
│
├── templates/
│   └── dashboard.html             # 대시보드 메인 페이지
│
├── static/
│   ├── css/
│   │   └── style.css              # 스타일시트 (Glassmorphism)
│   ├── js/
│   │   └── dashboard.js           # 대시보드 JavaScript
│   └── images/
│       └── mcqueen.png            # 맥퀸쌤 프로필 이미지
│
└── venv/                           # Python 가상환경 (Git 제외)
```

## 🚀 설치 및 실행 방법

### 1. 저장소 클론

```bash
git clone <repository-url>
cd donation_dashboard
```

### 2. 가상환경 생성 및 활성화

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. 패키지 설치

```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정

`.env` 파일을 생성하고 다음 내용을 입력:

```env
GOOGLE_CREDENTIALS_FILE=your-service-account-key.json
GOOGLE_SHEETS_URL=https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit
```

### 5. Google Service Account 설정

1. [Google Cloud Console](https://console.cloud.google.com/)에서 프로젝트 생성
2. Google Sheets API 활성화
3. Service Account 생성 및 JSON 키 다운로드
4. 다운로드한 JSON 파일을 프로젝트 루트에 저장
5. Google Sheets를 Service Account 이메일과 공유 (읽기 권한)

### 6. 애플리케이션 실행

```bash
python app.py
```

브라우저에서 `http://127.0.0.1:5000` 접속

## 📊 Google Sheets 데이터 형식

Google Sheets의 첫 번째 시트는 다음과 같은 형식이어야 합니다:

| 날짜       | 이름   | 금액    | 비고        |
|-----------|--------|---------|------------|
| 2024-11-01| 홍길동 | 50000   | 응원합니다  |
| 2024-11-03| 김철수 | 30000   |            |
| 2024-11-05| 이영희 | 100000  | 화이팅!    |

- **날짜**: `YYYY-MM-DD`, `YYYY/MM/DD`, `YYYYMMDD` 형식 지원
- **이름**: 기부자 이름 (대시보드에서 자동 익명 처리)
- **금액**: 숫자만 입력 (콤마 있어도 됨)
- **비고**: 선택 사항

## 🔌 API 엔드포인트

### GET `/api/total`
총 누적 기부금을 반환합니다.

**응답 예시:**
```json
{
  "total": 1500000
}
```

### GET `/api/monthly`
월별 기부금 추이를 반환합니다 (최근 12개월).

**응답 예시:**
```json
{
  "monthly": [
    {"month": "2024-10", "amount": 500000},
    {"month": "2024-11", "amount": 800000}
  ]
}
```

### GET `/api/recent`
최근 10개 기부 내역을 반환합니다 (이름 익명 처리).

**응답 예시:**
```json
{
  "recent": [
    {"date": "2024-11-08", "name": "홍O동", "amount": 100000},
    {"date": "2024-11-05", "name": "김O수", "amount": 50000}
  ]
}
```

## ✅ 현재 완료 상황

### Phase 1: 기본 구조 및 백엔드 (완료 ✓)
- [x] Flask 애플리케이션 구조 설정
- [x] Google Sheets API 연동 모듈 구현
- [x] API 엔드포인트 3개 개발
  - [x] `/api/total` - 총 누적 기부금
  - [x] `/api/monthly` - 월별 기부 추이
  - [x] `/api/recent` - 최근 기부 내역
- [x] 기부자 이름 익명 처리 기능
- [x] 에러 핸들링 및 예외 처리
- [x] 환경 변수를 통한 설정 관리

### Phase 2: 프론트엔드 UI/UX (완료 ✓)
- [x] HTML 템플릿 구조 작성
- [x] Glassmorphism 디자인 스타일 적용
- [x] 애니메이션 그라데이션 배경
- [x] 반응형 디자인 (모바일/태블릿/데스크톱)
- [x] Chart.js로 월별 기부 추이 그래프 구현
- [x] 다채로운 컬러 스킴 적용
- [x] 맥퀸쌤 프로필 이미지 헤더 추가
- [x] 최근 기부 내역 테이블 UI

### Phase 3: 데이터 연동 및 실시간 업데이트 (완료 ✓)
- [x] JavaScript로 API 연동
- [x] 자동 새로고침 (30초 간격)
- [x] 로딩 상태 표시
- [x] 에러 처리 및 사용자 피드백
- [x] 마지막 업데이트 시간 표시
- [x] 금액 포맷팅 (천 단위 콤마)

### Phase 4: 프로젝트 문서화 (완료 ✓)
- [x] README.md 작성
- [x] 코드 주석 추가
- [x] .gitignore 설정
- [x] requirements.txt 정리

## 🔜 다음 작업 계획

### Phase 5: 테스트 및 검증 (완료 ✓)
- [x] 로컬 서버 실행 테스트
- [x] Google Sheets 데이터 연동 확인
- [x] API 엔드포인트 테스트
- [x] 메인 대시보드 페이지 로드 확인
- [x] 자동 새로고침 기능 (JavaScript 구현 완료)

### Phase 6: 추가 기능 (선택 사항)
- [ ] 기부 목표 금액 설정 및 진행률 표시
- [ ] 기부자 순위/통계 (Top 기부자 등)
- [ ] 다크 모드 지원
- [ ] PDF 리포트 생성 기능
- [ ] 관리자 페이지 (데이터 수동 갱신)

### Phase 7: 배포 (준비 완료 ✓)
- [x] Render 배포 설정 파일 생성 (`render.yaml`)
- [x] 환경 변수를 통한 Google Credentials 지원
- [x] 배포 가이드 문서 작성 (`DEPLOYMENT.md`)
- [x] Production-ready 설정 (gunicorn)
- [ ] 실제 Render 배포 및 테스트
- [ ] 커스텀 도메인 연결 (선택 사항)

## 🔧 트러블슈팅

### 서버 실행 문제

#### 1. 포트 충돌 (Address already in use)
**증상**: `OSError: [Errno 98] Address already in use`

**해결 방법**:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID번호> /F

# Mac/Linux
lsof -i :5000
kill -9 <PID번호>
```

또는 `app.py`에서 포트 번호 변경:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # 5000 → 5001
```

#### 2. 가상환경 활성화 안 됨
**증상**: `ModuleNotFoundError: No module named 'flask'`

**해결 방법**:
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

프롬프트 앞에 `(venv)`가 표시되면 정상 활성화된 것입니다.

### Google Sheets 연동 문제

#### 3. 인증 오류 (Permission denied)
**증상**: API 호출 시 `error: 'Permission denied'`

**해결 방법**:
1. Google Sheets를 Service Account 이메일과 공유했는지 확인
2. Service Account 이메일 확인:
   ```bash
   # JSON 파일에서 client_email 찾기
   cat donation-dashboard-*.json | grep client_email
   ```
3. Google Sheets에서 **공유** → Service Account 이메일 입력 → **뷰어** 권한 부여

#### 4. Credentials 파일을 찾을 수 없음
**증상**: `FileNotFoundError: Credentials 파일을 찾을 수 없습니다`

**해결 방법**:
1. `.env` 파일의 `GOOGLE_CREDENTIALS_FILE` 경로 확인
2. JSON 파일이 프로젝트 루트에 있는지 확인
3. 파일명이 정확히 일치하는지 확인 (대소문자 구분)

#### 5. Sheets URL 오류
**증상**: `gspread.exceptions.SpreadsheetNotFound`

**해결 방법**:
1. `.env`의 `GOOGLE_SHEETS_URL` 확인
2. 올바른 형식: `https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit`
3. Sheets가 삭제되지 않았는지 확인

### 데이터 표시 문제

#### 6. 총 누적 금액이 0원
**증상**: 대시보드에 `₩0` 표시

**해결 방법**:
1. Google Sheets 데이터 형식 확인:
   - 첫 번째 행: 헤더 (`날짜`, `이름`, `금액`, `비고`)
   - 금액 열에 숫자만 입력 (콤마 있어도 됨)
2. 브라우저 콘솔(F12) 확인하여 API 에러 메시지 확인
3. 서버 터미널에서 에러 로그 확인

#### 7. 그래프가 표시되지 않음
**증상**: 월별 기부 추이 그래프가 빈 화면

**해결 방법**:
1. 브라우저 콘솔(F12) → Network 탭에서 `/api/monthly` 응답 확인
2. Chart.js CDN 로딩 확인 (인터넷 연결 필요)
3. 브라우저 캐시 삭제 후 새로고침 (Ctrl+Shift+R)

#### 8. 날짜 파싱 오류
**증상**: 월별 그래프에 데이터가 누락됨

**해결 방법**:
- Google Sheets 날짜 형식을 다음 중 하나로 통일:
  - `2024-11-01` (권장)
  - `2024/11/01`
  - `20241101`

### 브라우저 문제

#### 9. 대시보드가 로딩 중에서 멈춤
**증상**: "로딩 중..." 메시지가 계속 표시

**해결 방법**:
1. 브라우저 콘솔(F12) 확인
2. Flask 서버가 실행 중인지 확인
3. API 엔드포인트 직접 테스트:
   ```bash
   curl http://127.0.0.1:5000/api/total
   ```

#### 10. CORS 오류
**증상**: `Access-Control-Allow-Origin` 에러

**해결 방법**:
- 이미 Flask-CORS가 활성화되어 있으므로, 브라우저에서 `http://127.0.0.1:5000` 직접 접속
- `localhost` 대신 `127.0.0.1` 사용

### 성능 문제

#### 11. 대시보드 로딩이 느림
**증상**: 페이지 로드에 5초 이상 소요

**해결 방법**:
1. Google Sheets 데이터 크기 확인 (1000행 이하 권장)
2. `sheets_client.py`의 캐싱 활용 (이미 구현됨)
3. 필요시 `get_recent_donations(limit=10)`의 limit 값 조정

## 🌐 배포

### Render 배포

이 프로젝트는 Render를 통해 무료로 배포할 수 있습니다.

**배포 방법:**
1. 자세한 배포 가이드는 [`DEPLOYMENT.md`](./DEPLOYMENT.md) 참조
2. GitHub 저장소에 코드 푸시
3. Render에서 새 Web Service 생성
4. 환경 변수 설정:
   - `GOOGLE_SHEETS_URL`: Google Sheets URL
   - `GOOGLE_CREDENTIALS_JSON`: Service Account JSON 전체 내용
5. 자동 배포 완료

**배포 파일:**
- `render.yaml`: Render 배포 설정
- `DEPLOYMENT.md`: 상세 배포 가이드
- `requirements.txt`: Python 패키지 (gunicorn 포함)

**무료 플랜 특징:**
- SSL/HTTPS 자동 지원
- 커스텀 도메인 연결 가능
- 15분 비활동 시 슬립 모드 (재활성화 약 30초)

## 🔒 보안 고려사항

- `.env` 파일과 Service Account JSON 키는 절대 Git에 커밋하지 않습니다
- Google Sheets는 Service Account와만 공유하고, 공개 설정하지 않습니다
- 기부자 개인정보 보호를 위해 이름을 자동 익명 처리합니다
- API는 읽기 전용으로만 Google Sheets에 접근합니다
- Render 배포 시 환경 변수를 통해 안전하게 Credentials 관리

## 🙏 개인정보 보호

대시보드에 표시되는 기부자 이름은 자동으로 익명 처리됩니다:
- 1글자: `O`
- 2글자: `홍O`
- 3글자 이상: `홍O동`, `김O찬` (첫 글자 + O + 마지막 글자)

## 📝 라이선스

이 프로젝트는 교육 및 자선 목적으로 제작되었습니다.

## 💬 문의

프로젝트 관련 문의사항은 이슈를 등록해주세요.

---

**만든 날짜**: 2024년 11월 9일
**마지막 업데이트**: 2024년 11월 10일
**버전**: 1.0.0
