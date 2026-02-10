# Task List

## 완료된 작업 (Completed)

### 로그인 기능 구현 (2026-02-10)
- [x] Feature 1: 사용자 인증 모델 및 데이터베이스 스키마
- [x] Feature 2: 비밀번호 암호화 및 보안 유틸리티
- [x] Feature 3: 회원가입 API
- [x] Feature 4: 로그인 API (JWT 토큰 발급)
- [x] Feature 5: 토큰 검증 및 사용자 정보 조회 API
- [x] Feature 6: 회원가입 페이지 UI
- [x] Feature 7: 로그인 페이지 UI
- [x] Feature 8: 인증 상태 관리 (Context/Provider)
- [x] Feature 9: 보호된 라우트 처리 (Middleware)
- [x] Feature 10: 로그아웃 기능
- [x] 개발 계획 문서 작성 (login_todo.md)
- [x] 개발 가이드 작성 (dev.md)
- [x] 테스트 결과 문서 작성 (test.md)
- [x] GitHub repository 생성 (module_4_3)

## 진행 중 작업 (In Progress)

- 없음

## 대기 중 작업 (TODO)

### 우선순위 1 (High Priority)
- [ ] 프로덕션 배포 준비
  - [ ] HTTPS 설정
  - [ ] 환경변수 보안 강화
  - [ ] SECRET_KEY 재생성

### 우선순위 2 (Medium Priority)
- [ ] 프로필 관리 기능
  - [ ] 프로필 수정 API
  - [ ] 비밀번호 변경 API
  - [ ] 프로필 수정 페이지
- [ ] Refresh token 구현
  - [ ] Refresh token 발급
  - [ ] Access token 갱신 엔드포인트
  - [ ] 자동 토큰 갱신 로직

### 우선순위 3 (Low Priority)
- [ ] 비밀번호 재설정
  - [ ] 이메일 인증
  - [ ] 임시 토큰 발급
  - [ ] 비밀번호 재설정 페이지
- [ ] 소셜 로그인
  - [ ] Google OAuth 연동
  - [ ] GitHub OAuth 연동
- [ ] 권한 관리
  - [ ] User/Admin 역할 추가
  - [ ] 권한 기반 접근 제어 (RBAC)
  - [ ] 관리자 대시보드
- [ ] 보안 강화
  - [ ] Rate limiting
  - [ ] CSRF 보호
  - [ ] 계정 잠금 (로그인 실패 시)

### 우선순위 4 (Nice to Have)
- [ ] 테스트 코드
  - [ ] 백엔드 단위 테스트 (pytest)
  - [ ] 프론트엔드 컴포넌트 테스트 (Jest)
  - [ ] E2E 테스트 (Playwright)
- [ ] CI/CD
  - [ ] GitHub Actions 설정
  - [ ] 자동 빌드/테스트
  - [ ] 자동 배포
- [ ] 모니터링
  - [ ] 로그 시스템
  - [ ] 에러 트래킹 (Sentry)
  - [ ] 성능 모니터링

## 백로그 (Backlog)

- 이메일 인증 (회원가입 시)
- 2단계 인증 (2FA)
- 사용자 활동 로그
- 계정 삭제 기능
- 다크 모드
- 다국어 지원 (i18n)
- API 문서 자동화 (Swagger 개선)

## 참고 문서

- [로그인 기능 개발 계획](./login_todo.md)
- [개발 가이드](./dev.md)
- [테스트 결과](./test.md)
- [포팅 가이드](./Porting_guide.md)
