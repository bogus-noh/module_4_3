# Login Feature Development Plan

로그인 기능 개발을 위한 Feature 단위 작업 목록

## Feature 1: 사용자 인증 모델 및 데이터베이스 스키마

### BE
- [ ] User 모델 생성 (`backend/app/models/user.py`)
  - id, username, email, hashed_password, created_at, updated_at 필드
- [ ] User 스키마 생성 (`backend/app/schemas/user.py`)
  - UserCreate, UserResponse, UserInDB 스키마
- [ ] 데이터베이스 마이그레이션 (SQLAlchemy Base에 User 모델 등록)

### FE
- N/A

### Kernel
- N/A

---

## Feature 2: 비밀번호 암호화 및 보안 유틸리티

### BE
- [ ] 비밀번호 해싱 유틸리티 함수 (`backend/app/utils/security.py`)
  - `hash_password()`: bcrypt를 사용한 비밀번호 해싱
  - `verify_password()`: 비밀번호 검증
- [ ] JWT 토큰 생성/검증 유틸리티
  - `create_access_token()`: JWT 액세스 토큰 생성
  - `decode_token()`: JWT 토큰 디코딩 및 검증
- [ ] 환경변수 설정 (SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES)

### FE
- N/A

### Kernel
- N/A

---

## Feature 3: 회원가입 API

### BE
- [ ] 회원가입 엔드포인트 (`backend/app/routers/auth.py`)
  - `POST /api/auth/register`
  - 이메일/사용자명 중복 체크
  - 비밀번호 해싱 후 DB 저장
- [ ] 입력값 검증 (이메일 형식, 비밀번호 최소 길이 등)
- [ ] 에러 핸들링 (중복 사용자, 유효하지 않은 입력)

### FE
- N/A

### Kernel
- N/A

---

## Feature 4: 로그인 API (JWT 토큰 발급)

### BE
- [ ] 로그인 엔드포인트 (`backend/app/routers/auth.py`)
  - `POST /api/auth/login`
  - 사용자 인증 (username/email + password)
  - JWT 액세스 토큰 발급
- [ ] 로그인 실패 처리 (잘못된 자격증명)
- [ ] 토큰 응답 스키마 (`TokenResponse`)

### FE
- N/A

### Kernel
- N/A

---

## Feature 5: 토큰 검증 및 사용자 정보 조회 API

### BE
- [ ] 현재 사용자 정보 조회 엔드포인트
  - `GET /api/auth/me`
  - JWT 토큰에서 사용자 정보 추출
- [ ] 인증 의존성 함수 (`get_current_user`)
  - Authorization 헤더에서 토큰 추출 및 검증
  - 보호된 엔드포인트에서 재사용 가능
- [ ] 토큰 만료 처리

### FE
- N/A

### Kernel
- N/A

---

## Feature 6: 회원가입 페이지 UI

### BE
- N/A

### FE
- [ ] 회원가입 페이지 생성 (`frontend/src/app/register/page.tsx`)
- [ ] 회원가입 폼 컴포넌트 (`frontend/src/components/RegisterForm.tsx`)
  - 이메일, 사용자명, 비밀번호, 비밀번호 확인 입력 필드
  - 클라이언트 측 유효성 검증
- [ ] 회원가입 API 호출 로직
- [ ] 성공/실패 메시지 표시
- [ ] 회원가입 후 자동 로그인 또는 로그인 페이지로 리다이렉트

### Kernel
- N/A

---

## Feature 7: 로그인 페이지 UI

### BE
- N/A

### FE
- [ ] 로그인 페이지 생성 (`frontend/src/app/login/page.tsx`)
- [ ] 로그인 폼 컴포넌트 (`frontend/src/components/LoginForm.tsx`)
  - 이메일/사용자명, 비밀번호 입력 필드
  - "Remember me" 체크박스 (선택적)
- [ ] 로그인 API 호출 로직
- [ ] JWT 토큰을 로컬스토리지/쿠키에 저장
- [ ] 로그인 성공 시 홈 페이지 또는 대시보드로 리다이렉트
- [ ] 에러 메시지 표시

### Kernel
- N/A

---

## Feature 8: 인증 상태 관리 (Context/Provider)

### BE
- N/A

### FE
- [ ] AuthContext 생성 (`frontend/src/contexts/AuthContext.tsx`)
  - 현재 사용자 상태 관리
  - 로그인/로그아웃 함수 제공
  - 토큰 만료 확인
- [ ] AuthProvider로 앱 래핑 (`frontend/src/app/layout.tsx`)
- [ ] useAuth 커스텀 훅 생성
- [ ] 페이지 로드 시 토큰 유효성 검증 및 사용자 정보 자동 조회

### Kernel
- N/A

---

## Feature 9: 보호된 라우트 처리 (Middleware)

### BE
- N/A

### FE
- [ ] ProtectedRoute 컴포넌트 생성 (`frontend/src/components/ProtectedRoute.tsx`)
  - 인증되지 않은 사용자는 로그인 페이지로 리다이렉트
- [ ] Next.js Middleware 설정 (선택적, `frontend/src/middleware.ts`)
  - 특정 경로에 대한 접근 제어
- [ ] 보호가 필요한 페이지에 ProtectedRoute 적용

### Kernel
- N/A

---

## Feature 10: 로그아웃 기능

### BE
- [ ] 로그아웃 엔드포인트 (선택적)
  - `POST /api/auth/logout`
  - 토큰 블랙리스트 처리 (필요시)

### FE
- [ ] 로그아웃 버튼 컴포넌트 추가 (헤더/네비게이션)
- [ ] 로그아웃 함수 구현
  - 로컬스토리지/쿠키에서 토큰 제거
  - AuthContext 상태 초기화
  - 로그인 페이지로 리다이렉트
- [ ] 로그아웃 후 보호된 페이지 접근 불가 확인

### Kernel
- N/A

---

## 추가 고려사항

### 보안
- HTTPS 사용 (프로덕션 환경)
- CORS 설정 검토
- Rate limiting (무차별 대입 공격 방지)
- XSS, CSRF 보호

### UX 개선
- 로딩 스피너
- 비밀번호 표시/숨김 토글
- "비밀번호 찾기" 기능 (추후 구현)
- 소셜 로그인 (추후 구현)

### 테스트
- 백엔드 API 유닛 테스트
- 프론트엔드 컴포넌트 테스트
- E2E 테스트 (로그인 플로우)
