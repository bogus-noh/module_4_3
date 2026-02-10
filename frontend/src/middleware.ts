import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

/**
 * Next.js Middleware
 * - 서버 사이드에서 특정 경로에 대한 접근 제어
 * - 클라이언트 사이드 ProtectedRoute와 함께 이중 보호
 */
export function middleware(request: NextRequest) {
  const token = request.cookies.get('token')?.value;
  const { pathname } = request.nextUrl;

  // 보호된 경로 목록
  const protectedPaths = ['/dashboard', '/profile'];

  // 보호된 경로이고 토큰이 없으면 로그인 페이지로 리다이렉트
  if (protectedPaths.some((path) => pathname.startsWith(path))) {
    if (!token) {
      const loginUrl = new URL('/login', request.url);
      loginUrl.searchParams.set('redirect', pathname);
      return NextResponse.redirect(loginUrl);
    }
  }

  // 로그인/회원가입 페이지에 이미 토큰이 있으면 대시보드로 리다이렉트
  if (['/login', '/register'].includes(pathname) && token) {
    return NextResponse.redirect(new URL('/dashboard', request.url));
  }

  return NextResponse.next();
}

// Middleware가 실행될 경로 설정
export const config = {
  matcher: ['/dashboard/:path*', '/profile/:path*', '/login', '/register'],
};
