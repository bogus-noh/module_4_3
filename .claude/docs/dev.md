# 개발 가이드 (Development Guide)

이 문서는 로그인 기능 개발을 포함한 전체 개발 계획을 요약합니다.

## 프로젝트 개요

- **기술 스택**: Next.js 14 + FastAPI + SQLite
- **인증 방식**: JWT (JSON Web Token)
- **비밀번호 암호화**: bcrypt
- **아키텍처**: 프론트엔드/백엔드 분리

---

## 개발 단계별 요약

### Phase 1: 백엔드 인증 시스템 (Feature 1-5)

#### Feature 1: 데이터베이스 스키마
- **목적**: 사용자 데이터 저장을 위한 모델 및 스키마 정의
- **작업**:
  - User 모델 생성 (id, username, email, hashed_password, created_at, updated_at)
  - Pydantic 스키마 (UserCreate, UserResponse, UserInDB)
  - SQLAlchemy Base 등록

#### Feature 2: 보안 유틸리티
- **목적**: 비밀번호 암호화 및 JWT 토큰 관리
- **작업**:
  - bcrypt 비밀번호 해싱/검증 함수
  - JWT 토큰 생성/디코딩 함수
  - 환경변수 설정 (.env: SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES)

#### Feature 3: 회원가입 API
- **목적**: 새 사용자 등록 엔드포인트
- **엔드포인트**: `POST /api/auth/register`
- **작업**:
  - 이메일/사용자명 중복 체크
  - 비밀번호 해싱 후 DB 저장
  - HTTP 400 에러 처리 (중복 사용자)

#### Feature 4: 로그인 API
- **목적**: 사용자 인증 및 JWT 토큰 발급
- **엔드포인트**: `POST /api/auth/login`
- **작업**:
  - username 또는 email로 로그인
  - 비밀번호 검증
  - JWT 액세스 토큰 발급
  - HTTP 401 에러 처리 (잘못된 자격증명)

#### Feature 5: 토큰 검증 및 사용자 정보 조회
- **목적**: 보호된 엔드포인트를 위한 인증 의존성
- **엔드포인트**: `GET /api/auth/me`
- **작업**:
  - Authorization 헤더에서 Bearer 토큰 추출
  - 토큰 검증 및 사용자 조회
  - `get_current_user()` 의존성 함수 (재사용 가능)

---

### Phase 2: 프론트엔드 UI 구현 (Feature 6-7)

#### Feature 6: 회원가입 페이지
- **경로**: `/register`
- **작업**:
  - RegisterForm 컴포넌트
  - 입력 필드: 사용자명, 이메일, 비밀번호, 비밀번호 확인
  - 클라이언트 측 유효성 검증
  - 비밀번호 표시/숨김 토글
  - 성공 시 자동 로그인 및 홈으로 리다이렉트

#### Feature 7: 로그인 페이지
- **경로**: `/login`
- **작업**:
  - LoginForm 컴포넌트
  - 입력 필드: 이메일/사용자명, 비밀번호
  - Remember Me 체크박스
  - JWT 토큰을 localStorage에 저장
  - 성공 시 홈으로 리다이렉트

---

### Phase 3: 인증 상태 관리 (Feature 8-10)

#### Feature 8: 전역 인증 컨텍스트
- **목적**: 애플리케이션 전체에서 인증 상태 공유
- **작업**:
  - AuthContext 생성 (user, isLoading, isAuthenticated)
  - login(token), logout() 함수
  - useAuth 커스텀 훅
  - 페이지 로드 시 자동 인증 확인 (localStorage 토큰 검증)
  - AuthProvider로 앱 래핑

#### Feature 9: 보호된 라우트
- **목적**: 인증이 필요한 페이지 보호
- **작업**:
  - ProtectedRoute 컴포넌트 (클라이언트 사이드)
  - Next.js Middleware (서버 사이드)
  - 보호된 페이지 예시 (/dashboard, /profile)
  - 인증되지 않은 사용자 자동 리다이렉트

#### Feature 10: 로그아웃 기능
- **목적**: 사용자 로그아웃 및 세션 종료
- **작업**:
  - 공통 Header/Navbar 컴포넌트
  - 로그아웃 버튼 (확인 대화상자)
  - localStorage 토큰 제거
  - AuthContext 상태 초기화
  - 로그인 페이지로 리다이렉트

---

## API 엔드포인트 목록

| 메서드 | 경로 | 설명 | 인증 필요 |
|--------|------|------|-----------|
| POST | /api/auth/register | 회원가입 | ❌ |
| POST | /api/auth/login | 로그인 (JWT 발급) | ❌ |
| GET | /api/auth/me | 현재 사용자 정보 조회 | ✅ |

---

## 프론트엔드 페이지 목록

| 경로 | 설명 | 보호 여부 |
|------|------|-----------|
| / | 홈 페이지 | ❌ |
| /register | 회원가입 페이지 | ❌ |
| /login | 로그인 페이지 | ❌ |
| /dashboard | 대시보드 | ✅ |
| /profile | 프로필 페이지 | ✅ |

---

## 디렉토리 구조

```
backend/
├── app/
│   ├── models/
│   │   └── user.py                 # User 모델
│   ├── schemas/
│   │   ├── user.py                 # User 스키마
│   │   └── auth.py                 # 인증 스키마
│   ├── routers/
│   │   └── auth.py                 # 인증 라우터
│   ├── utils/
│   │   └── security.py             # 보안 유틸리티
│   ├── config.py                   # 환경변수 설정
│   ├── database.py                 # DB 연결
│   └── main.py                     # FastAPI 앱
├── .env                            # 환경변수
└── requirements.txt                # Python 패키지

frontend/
├── src/
│   ├── app/
│   │   ├── register/page.tsx       # 회원가입 페이지
│   │   ├── login/page.tsx          # 로그인 페이지
│   │   ├── dashboard/page.tsx      # 대시보드 페이지
│   │   ├── profile/page.tsx        # 프로필 페이지
│   │   └── layout.tsx              # 루트 레이아웃 (AuthProvider)
│   ├── components/
│   │   ├── RegisterForm.tsx        # 회원가입 폼
│   │   ├── LoginForm.tsx           # 로그인 폼
│   │   ├── ProtectedRoute.tsx      # 보호된 라우트
│   │   └── Header.tsx              # 공통 헤더
│   ├── contexts/
│   │   └── AuthContext.tsx         # 인증 컨텍스트
│   ├── hooks/
│   │   └── useAuth.ts              # useAuth 훅
│   ├── lib/
│   │   └── api.ts                  # API 유틸리티
│   └── middleware.ts               # Next.js 미들웨어
└── package.json
```

---

## 환경 설정

### 백엔드 (.env)
```env
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./app.db
CORS_ORIGINS=http://localhost:3000
```

### 필수 패키지

**백엔드:**
- fastapi
- uvicorn
- sqlalchemy
- pydantic
- pydantic-settings
- passlib[bcrypt]
- python-jose[cryptography]
- python-multipart

**프론트엔드:**
- next
- react
- typescript
- tailwindcss

---

## 실행 방법

### 백엔드 서버
```bash
cd backend
.venv\Scripts\activate
uvicorn app.main:app --reload
```
→ http://localhost:8000/docs (Swagger UI)

### 프론트엔드 서버
```bash
cd frontend
npm run dev
```
→ http://localhost:3000

---

## 보안 고려사항

### 구현됨
✅ bcrypt 비밀번호 해싱
✅ JWT 토큰 기반 인증
✅ 보호된 라우트 (클라이언트 + 서버)
✅ CORS 설정
✅ 입력값 검증 (Pydantic)

### 추가 권장사항
- HTTPS 사용 (프로덕션)
- Rate limiting (무차별 대입 공격 방지)
- Refresh token 구현
- 비밀번호 찾기 기능
- 이메일 인증
- 2단계 인증 (2FA)

---

## 테스트 시나리오

1. **회원가입 플로우**
   - /register 접속
   - 폼 작성 (사용자명, 이메일, 비밀번호)
   - 제출 → 자동 로그인 → 홈으로 이동

2. **로그인 플로우**
   - /login 접속
   - 이메일/사용자명 + 비밀번호 입력
   - 제출 → JWT 토큰 저장 → 홈으로 이동

3. **보호된 페이지 접근**
   - 로그인 상태에서 /dashboard 접근 → 정상 표시
   - 로그아웃 상태에서 /dashboard 접근 → /login으로 리다이렉트

4. **로그아웃**
   - 헤더의 로그아웃 버튼 클릭
   - 확인 → 토큰 삭제 → /login으로 이동

5. **세션 유지**
   - 로그인 후 페이지 새로고침 → 로그인 상태 유지
   - localStorage 토큰 삭제 후 새로고침 → 자동 로그아웃

---

## 문제 해결

### 백엔드 서버가 시작되지 않음
- 가상환경 활성화 확인: `.venv\Scripts\activate`
- 패키지 설치 확인: `pip install -r requirements.txt`
- .env 파일 존재 확인

### 프론트엔드에서 API 호출 실패
- 백엔드 서버 실행 확인 (http://localhost:8000)
- CORS 설정 확인 (config.py)
- 브라우저 콘솔에서 네트워크 에러 확인

### 토큰 인증 실패
- localStorage에 'access_token' 존재 확인
- 토큰 만료 시간 확인 (30분)
- Authorization 헤더 형식 확인: `Bearer <token>`

---

## 다음 단계 (추가 기능)

1. **프로필 관리**
   - 프로필 수정 API
   - 비밀번호 변경
   - 계정 삭제

2. **비밀번호 재설정**
   - 이메일 인증
   - 임시 토큰 발급
   - 비밀번호 재설정 페이지

3. **소셜 로그인**
   - Google OAuth
   - GitHub OAuth
   - 카카오/네이버 로그인

4. **권한 관리**
   - 사용자 역할 (User, Admin)
   - 권한 기반 접근 제어 (RBAC)
   - 관리자 대시보드

5. **테스트**
   - 백엔드 단위 테스트 (pytest)
   - 프론트엔드 컴포넌트 테스트 (Jest)
   - E2E 테스트 (Playwright)

---

**작성일**: 2026-02-10
**버전**: 1.0
**상태**: ✅ 모든 Feature (1-10) 구현 완료
