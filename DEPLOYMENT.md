# Render 배포 가이드

이 문서는 맥퀸쌤 스터디 기부금 대시보드를 Render에 배포하는 방법을 설명합니다.

## 📋 배포 전 체크리스트

배포하기 전에 다음 항목들을 확인하세요:

- [ ] GitHub 저장소에 코드가 푸시되어 있음
- [ ] `.gitignore`에 `.env`, `*.json`, `venv/` 등이 포함되어 있음
- [ ] `requirements.txt`에 모든 필요한 패키지가 포함되어 있음
- [ ] `render.yaml` 파일이 프로젝트 루트에 있음
- [ ] Google Service Account JSON 키 파일을 가지고 있음
- [ ] Google Sheets URL을 알고 있음
- [ ] Google Sheets가 Service Account 이메일과 공유되어 있음 (뷰어 권한)

## 🔑 필요한 환경 변수

Render에서 설정해야 할 환경 변수는 다음 2개입니다:

### 1. `GOOGLE_SHEETS_URL`
Google Sheets의 URL입니다.

**형식:**
```
https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit
```

**예시:**
```
https://docs.google.com/spreadsheets/d/15L0GWCE5ZJDW8y-wC7r7RBCQANAf3z12unP-3apN3uo/edit
```

### 2. `GOOGLE_CREDENTIALS_JSON`
Google Service Account JSON 키의 **전체 내용**을 문자열로 입력합니다.

**형식:**
- JSON 파일의 전체 내용을 복사해서 붙여넣기
- 줄바꿈과 공백을 포함한 전체 JSON 구조를 그대로 사용

**예시 구조:**
```json
{
  "type": "service_account",
  "project_id": "your-project-id",
  "private_key_id": "key-id",
  "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
  "client_email": "your-service-account@your-project.iam.gserviceaccount.com",
  "client_id": "123456789",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "..."
}
```

## 🚀 Render 배포 단계별 가이드

### 1. GitHub 저장소 준비

```bash
# 저장소가 없다면 생성
cd donation_dashboard
git init
git add .
git commit -m "Initial commit for Render deployment"

# GitHub에 저장소 생성 후
git remote add origin https://github.com/YOUR_USERNAME/donation-dashboard.git
git branch -M main
git push -u origin main
```

### 2. Render 계정 생성 및 로그인

1. [Render.com](https://render.com)에 접속
2. GitHub 계정으로 로그인 또는 회원가입
3. 무료 플랜 선택

### 3. 새 Web Service 생성

1. 대시보드에서 **"New +"** 버튼 클릭
2. **"Web Service"** 선택
3. GitHub 저장소 연결:
   - **"Connect a repository"** 클릭
   - 저장소 목록에서 `donation-dashboard` 선택
   - 또는 저장소 URL 직접 입력

### 4. 서비스 설정

다음 항목들을 입력하세요:

| 항목 | 값 |
|------|-----|
| **Name** | `donation-dashboard` (또는 원하는 이름) |
| **Region** | `Singapore` (가장 가까운 지역) |
| **Branch** | `main` |
| **Root Directory** | (비워둠) |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Plan** | `Free` |

### 5. 환경 변수 설정

**Environment Variables** 섹션에서 다음 변수들을 추가합니다:

#### 방법 1: 수동으로 추가

1. **"Add Environment Variable"** 클릭
2. 첫 번째 변수:
   - Key: `GOOGLE_SHEETS_URL`
   - Value: `https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit`

3. **"Add Environment Variable"** 다시 클릭
4. 두 번째 변수:
   - Key: `GOOGLE_CREDENTIALS_JSON`
   - Value: (JSON 파일 전체 내용 복사 붙여넣기)

#### 방법 2: .env 파일에서 복사

로컬의 `donation-dashboard-XXXXXX.json` 파일을 열어서 전체 내용을 복사합니다:

```bash
# Windows
notepad donation-dashboard-*.json

# Mac/Linux
cat donation-dashboard-*.json | pbcopy  # Mac
cat donation-dashboard-*.json | xclip   # Linux
```

복사한 JSON 전체를 `GOOGLE_CREDENTIALS_JSON` 값에 붙여넣습니다.

### 6. 배포 시작

1. 모든 설정 확인
2. **"Create Web Service"** 버튼 클릭
3. Render가 자동으로 빌드 및 배포 시작
4. 배포 로그를 확인하며 대기 (약 3-5분 소요)

### 7. 배포 완료 확인

배포가 완료되면:
1. 상단에 **"Your service is live"** 메시지 표시
2. URL 확인: `https://donation-dashboard-XXXX.onrender.com`
3. 링크를 클릭하여 대시보드 확인

## ✅ 배포 후 확인 사항

배포가 성공했다면 다음을 확인하세요:

- [ ] 대시보드 페이지가 정상적으로 로드됨
- [ ] 총 누적 기부금이 올바르게 표시됨
- [ ] 월별 기부 추이 그래프가 표시됨
- [ ] 최근 기부 내역 테이블이 표시됨
- [ ] 30초 자동 새로고침이 작동함
- [ ] 맥퀸쌤 프로필 이미지가 표시됨

## 🔧 트러블슈팅

### 1. 빌드 실패

**증상**: "Build failed" 메시지

**해결 방법**:
- `requirements.txt` 파일이 올바른지 확인
- Python 버전 확인 (3.11 권장)
- 빌드 로그에서 에러 메시지 확인

### 2. 서버 시작 실패

**증상**: "Deploy failed" 또는 503 에러

**해결 방법**:
- 환경 변수가 올바르게 설정되었는지 확인
- `GOOGLE_CREDENTIALS_JSON`에 JSON 전체가 들어갔는지 확인
- 로그에서 에러 메시지 확인:
  ```
  Settings → Logs → Deploy logs
  ```

### 3. Google Sheets 연동 실패

**증상**: 데이터가 표시되지 않거나 "Permission denied" 에러

**해결 방법**:
1. Google Sheets가 Service Account 이메일과 공유되었는지 확인
2. Service Account 이메일 확인:
   - JSON의 `client_email` 필드 확인
3. Google Sheets에서:
   - **공유** 버튼 클릭
   - Service Account 이메일 입력
   - **뷰어** 권한 부여

### 4. 환경 변수 오류

**증상**: "GOOGLE_CREDENTIALS_JSON is not set" 에러

**해결 방법**:
1. Render 대시보드 → 해당 서비스 클릭
2. **Environment** 탭 클릭
3. 환경 변수 재확인 및 수정
4. 저장 후 자동 재배포 대기

### 5. 페이지가 로딩 중에서 멈춤

**증상**: "로딩 중..." 메시지가 계속 표시

**해결 방법**:
1. 브라우저 개발자 도구 (F12) → Console 확인
2. Network 탭에서 API 호출 실패 확인
3. Render 로그 확인:
   ```
   Settings → Logs → Service logs
   ```

## 🔄 업데이트 및 재배포

코드를 수정하고 재배포하려면:

```bash
# 변경사항 커밋
git add .
git commit -m "Update: 설명"
git push origin main
```

Render가 자동으로 새로운 배포를 시작합니다.

수동으로 재배포하려면:
1. Render 대시보드 → 해당 서비스
2. **Manual Deploy** 버튼 클릭
3. **Deploy latest commit** 선택

## 🌐 커스텀 도메인 연결 (선택 사항)

무료 플랜에서도 커스텀 도메인을 연결할 수 있습니다:

1. Render 대시보드 → 해당 서비스
2. **Settings** 탭
3. **Custom Domain** 섹션
4. **Add Custom Domain** 클릭
5. 도메인 입력 (예: `donation.yourdomain.com`)
6. DNS 설정 안내에 따라 CNAME 레코드 추가

## 💰 비용 안내

**Free 플랜 특징:**
- 월 750시간 무료 (약 31일)
- 15분 동안 요청이 없으면 자동 슬립 모드
- 슬립 모드에서 깨어나는데 약 30초 소요
- SSL 인증서 자동 발급 (HTTPS)
- 커스텀 도메인 지원

**Paid 플랜 (선택 사항):**
- $7/month부터 시작
- 슬립 모드 없음
- 더 빠른 성능
- 자동 스케일링

## 📊 모니터링

Render 대시보드에서 다음을 확인할 수 있습니다:

- **Metrics**: CPU, 메모리 사용량
- **Logs**: 실시간 애플리케이션 로그
- **Events**: 배포 이력
- **Health**: 서비스 상태

## 🔒 보안 권장사항

1. **환경 변수**: 절대 GitHub에 커밋하지 않기
2. **Service Account**: 최소 권한 원칙 (읽기 전용)
3. **정기 검토**: Service Account 키 주기적 갱신
4. **접근 제한**: Google Sheets 공유 범위 최소화

## 📞 지원

문제가 해결되지 않으면:
- Render 공식 문서: https://render.com/docs
- Render 커뮤니티: https://community.render.com
- 프로젝트 이슈: GitHub Issues

---

**배포 성공을 기원합니다!** 🎉
