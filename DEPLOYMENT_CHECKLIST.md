# 🚀 Render 배포 전 체크리스트

배포하기 전에 이 체크리스트의 모든 항목을 확인하세요.

## 📦 1. 로컬 환경 확인

### 코드 및 파일
- [ ] 모든 변경사항이 커밋되었는가?
- [ ] `.gitignore`에 다음이 포함되어 있는가?
  - [ ] `.env`
  - [ ] `*.json` (credentials 파일)
  - [ ] `venv/`
  - [ ] `__pycache__/`
- [ ] `requirements.txt`에 다음 패키지가 포함되어 있는가?
  - [ ] Flask==3.0.0
  - [ ] Flask-CORS==4.0.0
  - [ ] gspread==6.0.0
  - [ ] google-auth==2.25.2
  - [ ] python-dotenv==1.0.0
  - [ ] gunicorn==21.2.0
- [ ] `render.yaml` 파일이 프로젝트 루트에 있는가?
- [ ] `DEPLOYMENT.md` 문서가 작성되어 있는가?

### 로컬 테스트
- [ ] 로컬에서 Flask 서버가 정상적으로 실행되는가?
  ```bash
  cd donation_dashboard
  venv/Scripts/python.exe app.py
  ```
- [ ] http://127.0.0.1:5000 접속 시 대시보드가 표시되는가?
- [ ] API 엔드포인트가 모두 작동하는가?
  - [ ] `/api/total` - 총 누적 기부금
  - [ ] `/api/monthly` - 월별 기부 추이
  - [ ] `/api/recent` - 최근 기부 내역
- [ ] 30초 자동 새로고침이 작동하는가?

## 🔐 2. Google Sheets 설정 확인

### Service Account
- [ ] Google Service Account가 생성되어 있는가?
- [ ] Service Account JSON 키 파일을 가지고 있는가?
- [ ] JSON 파일의 위치를 알고 있는가? (예: `donation-dashboard-477714-4380840487be.json`)
- [ ] JSON 파일에서 `client_email` 주소를 확인했는가?
  ```json
  "client_email": "your-service-account@project.iam.gserviceaccount.com"
  ```

### Google Sheets 권한
- [ ] Google Sheets가 Service Account와 공유되어 있는가?
  1. Google Sheets 열기
  2. 우측 상단 "공유" 버튼 클릭
  3. Service Account 이메일 입력
  4. "뷰어" 권한 부여
- [ ] Sheets URL을 알고 있는가?
  ```
  https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit
  ```

### Sheets 데이터 구조
- [ ] 첫 번째 행이 헤더인가? (날짜, 이름, 금액, 비고)
- [ ] 날짜 형식이 `YYYY-MM-DD` 형식인가?
- [ ] 금액 열에 숫자가 올바르게 입력되어 있는가?

## 🐙 3. GitHub 저장소 준비

### 저장소 생성
- [ ] GitHub에 새 저장소를 생성했는가?
- [ ] 저장소 이름: `donation-dashboard` (또는 원하는 이름)
- [ ] 저장소가 Public 또는 Private인가? (Render는 둘 다 지원)

### 코드 푸시
```bash
# 체크리스트로 확인하세요
```
- [ ] Git 초기화 완료: `git init`
- [ ] 원격 저장소 연결 완료:
  ```bash
  git remote add origin https://github.com/YOUR_USERNAME/donation-dashboard.git
  ```
- [ ] 파일 스테이징: `git add .`
- [ ] 커밋: `git commit -m "Initial commit for Render deployment"`
- [ ] 푸시: `git push -u origin main`

### 푸시 후 확인
- [ ] GitHub 저장소에서 파일들이 올바르게 표시되는가?
- [ ] `.env` 파일이 **없는 것**을 확인했는가? (절대 푸시되면 안 됨!)
- [ ] `*.json` 파일이 **없는 것**을 확인했는가? (credentials 파일)

## 📋 4. Render 배포 준비

### 계정 설정
- [ ] [Render.com](https://render.com) 계정이 있는가?
- [ ] GitHub 계정과 연동되어 있는가?

### 환경 변수 준비
다음 정보를 미리 준비하세요:

#### GOOGLE_SHEETS_URL
- [ ] Google Sheets URL 복사 완료
  ```
  https://docs.google.com/spreadsheets/d/15L0GWCE5ZJDW8y-wC7r7RBCQANAf3z12unP-3apN3uo/edit
  ```

#### GOOGLE_CREDENTIALS_JSON
- [ ] Service Account JSON 파일 열기
  ```bash
  # Windows
  notepad donation-dashboard-*.json

  # Mac
  open -a TextEdit donation-dashboard-*.json

  # Linux
  cat donation-dashboard-*.json
  ```
- [ ] JSON 전체 내용 복사 (처음 `{`부터 마지막 `}`까지)
- [ ] 복사한 내용을 텍스트 파일에 임시 저장 (배포 시 붙여넣기 위해)

**주의사항:**
- JSON 전체를 복사해야 합니다 (약 20-30줄)
- 줄바꿈, 공백, 특수문자 모두 포함
- `private_key` 필드의 `\n`도 그대로 유지

## 🎯 5. 배포 실행

### Render Web Service 생성
- [ ] Render 대시보드 접속
- [ ] "New +" 버튼 클릭
- [ ] "Web Service" 선택
- [ ] GitHub 저장소 선택

### 서비스 설정 입력
- [ ] **Name**: `donation-dashboard`
- [ ] **Region**: `Singapore` (또는 가까운 지역)
- [ ] **Branch**: `main`
- [ ] **Runtime**: `Python 3`
- [ ] **Build Command**: `pip install -r requirements.txt`
- [ ] **Start Command**: `gunicorn app:app`
- [ ] **Plan**: `Free`

### 환경 변수 입력
- [ ] `GOOGLE_SHEETS_URL` 추가 완료
- [ ] `GOOGLE_CREDENTIALS_JSON` 추가 완료 (JSON 전체 내용)
- [ ] 환경 변수에 오타가 없는지 확인

### 배포 시작
- [ ] "Create Web Service" 버튼 클릭
- [ ] 배포 로그 확인 중...
- [ ] 빌드 성공 확인 (Build succeeded)
- [ ] 배포 성공 확인 (Deploy succeeded)
- [ ] "Your service is live" 메시지 확인

## ✅ 6. 배포 후 테스트

### URL 접속
- [ ] 배포된 URL 확인: `https://donation-dashboard-XXXX.onrender.com`
- [ ] 브라우저에서 URL 접속
- [ ] 페이지가 정상적으로 로드되는가? (최초 접속 시 30초 정도 소요 가능)

### 대시보드 기능 확인
- [ ] 맥퀸쌤 프로필 이미지가 표시되는가?
- [ ] 총 누적 기부금이 올바르게 표시되는가?
- [ ] 월별 기부 추이 그래프가 표시되는가?
- [ ] 최근 기부 내역 테이블이 표시되는가?
- [ ] 기부자 이름이 익명 처리되어 있는가? (예: 홍O동)
- [ ] 마지막 업데이트 시간이 표시되는가?

### 자동 새로고침 테스트
- [ ] 30초 후 데이터가 자동으로 새로고침되는가?
- [ ] 마지막 업데이트 시간이 갱신되는가?

### API 테스트
브라우저 개발자 도구(F12) → Network 탭에서 확인:
- [ ] `/api/total` 호출 성공 (200 OK)
- [ ] `/api/monthly` 호출 성공 (200 OK)
- [ ] `/api/recent` 호출 성공 (200 OK)

### 모바일 반응형 확인
- [ ] 모바일 화면에서 정상 표시되는가?
- [ ] 태블릿 화면에서 정상 표시되는가?

## 🎉 7. 완료!

모든 체크리스트를 완료했다면 배포 성공입니다!

### 다음 단계 (선택 사항)
- [ ] 커스텀 도메인 연결 (예: `donation.yourdomain.com`)
- [ ] Render 대시보드 북마크 추가
- [ ] 배포 URL을 팀원들과 공유

### 유지보수
- [ ] Render 로그 주기적 확인
- [ ] Google Sheets 데이터 업데이트
- [ ] Service Account 키 주기적 갱신 (6개월~1년)

---

## 🆘 문제 발생 시

체크리스트 중 하나라도 실패했다면:
1. [`DEPLOYMENT.md`](./DEPLOYMENT.md) 트러블슈팅 섹션 참조
2. Render 로그 확인: Settings → Logs
3. 환경 변수 재확인: Environment 탭

**자주 발생하는 문제:**
- 빌드 실패 → `requirements.txt` 확인
- 서버 시작 실패 → 환경 변수 확인
- 데이터 표시 안 됨 → Google Sheets 공유 권한 확인

---

**배포 성공을 기원합니다!** 🚀
