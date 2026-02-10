'use client';

import { ProtectedRoute } from '@/components/ProtectedRoute';
import { useAuth } from '@/hooks/useAuth';
import { useRouter } from 'next/navigation';

/**
 * Dashboard 페이지
 * - 인증된 사용자만 접근 가능
 * - 사용자 정보 표시
 * - 로그아웃 기능
 */
export default function DashboardPage() {
  return (
    <ProtectedRoute>
      <DashboardContent />
    </ProtectedRoute>
  );
}

function DashboardContent() {
  const { user } = useAuth();
  const router = useRouter();

  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4">
      <div className="max-w-4xl mx-auto">
        {/* 헤더 */}
        <header className="bg-white rounded-2xl shadow-xl p-6 mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-800">Dashboard</h1>
            <p className="text-gray-600 mt-1">환영합니다, {user?.username}님!</p>
          </div>
        </header>

        {/* 사용자 정보 카드 */}
        <div className="bg-white rounded-2xl shadow-xl p-6 mb-6">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">사용자 정보</h2>
          <div className="space-y-3">
            <div className="flex items-center">
              <span className="w-24 font-medium text-gray-700">사용자명:</span>
              <span className="text-gray-600">{user?.username}</span>
            </div>
            <div className="flex items-center">
              <span className="w-24 font-medium text-gray-700">이메일:</span>
              <span className="text-gray-600">{user?.email}</span>
            </div>
            <div className="flex items-center">
              <span className="w-24 font-medium text-gray-700">권한:</span>
              <span className="px-2 py-1 bg-blue-100 text-blue-700 rounded-md text-sm">
                사용자
              </span>
            </div>
          </div>
        </div>

        {/* 빠른 링크 */}
        <div className="bg-white rounded-2xl shadow-xl p-6">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">빠른 링크</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <button
              onClick={() => router.push('/profile')}
              className="p-4 border border-gray-200 rounded-lg hover:border-indigo-500 hover:bg-indigo-50 transition-colors text-left"
            >
              <h3 className="font-semibold text-gray-800 mb-1">프로필 설정</h3>
              <p className="text-sm text-gray-600">개인 정보를 수정합니다</p>
            </button>
            <button
              onClick={() => router.push('/')}
              className="p-4 border border-gray-200 rounded-lg hover:border-indigo-500 hover:bg-indigo-50 transition-colors text-left"
            >
              <h3 className="font-semibold text-gray-800 mb-1">홈으로</h3>
              <p className="text-sm text-gray-600">메인 페이지로 돌아갑니다</p>
            </button>
          </div>
        </div>
      </div>
    </main>
  );
}
