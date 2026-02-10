'use client';

import { useEffect } from 'react';
import { useAuth } from '@/hooks/useAuth';
import { useRouter } from 'next/navigation';

interface ProtectedRouteProps {
  children: React.ReactNode;
}

/**
 * ProtectedRoute 컴포넌트
 * - 인증되지 않은 사용자는 로그인 페이지로 리다이렉트
 * - 로딩 중일 때 스피너 표시
 * - 인증된 사용자는 자식 컴포넌트 렌더링
 */
export function ProtectedRoute({ children }: ProtectedRouteProps) {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      // 인증되지 않은 사용자는 로그인 페이지로 리다이렉트
      router.push('/login');
    }
  }, [isLoading, isAuthenticated, router]);

  // 로딩 중일 때 스피너 표시
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          <div className="flex flex-col items-center space-y-4">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
            <p className="text-gray-600">인증 확인 중...</p>
          </div>
        </div>
      </div>
    );
  }

  // 인증되지 않은 경우 null 반환 (리다이렉트 진행 중)
  if (!isAuthenticated) {
    return null;
  }

  // 인증된 사용자는 자식 컴포넌트 렌더링
  return <>{children}</>;
}
