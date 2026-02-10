'use client';

import { ProtectedRoute } from '@/components/ProtectedRoute';
import { useAuth } from '@/hooks/useAuth';
import { useRouter } from 'next/navigation';

/**
 * Profile 페이지
 * - 인증된 사용자만 접근 가능
 * - 사용자 프로필 정보 표시
 */
export default function ProfilePage() {
  return (
    <ProtectedRoute>
      <ProfileContent />
    </ProtectedRoute>
  );
}

function ProfileContent() {
  const { user } = useAuth();
  const router = useRouter();

  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4">
      <div className="max-w-2xl mx-auto">
        {/* 헤더 */}
        <header className="bg-white rounded-2xl shadow-xl p-6 mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-800">프로필</h1>
            <p className="text-gray-600 mt-1">내 정보 관리</p>
          </div>
        </header>

        {/* 프로필 카드 */}
        <div className="bg-white rounded-2xl shadow-xl p-8">
          <div className="flex flex-col items-center mb-6">
            {/* 프로필 아이콘 */}
            <div className="w-24 h-24 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-full flex items-center justify-center text-white text-4xl font-bold mb-4">
              {user?.username.charAt(0).toUpperCase()}
            </div>
            <h2 className="text-2xl font-bold text-gray-800">{user?.username}</h2>
            <p className="text-gray-600">{user?.email}</p>
          </div>

          {/* 상세 정보 */}
          <div className="border-t pt-6 space-y-4">
            <div className="flex justify-between items-center py-3 border-b">
              <span className="font-medium text-gray-700">사용자명</span>
              <span className="text-gray-600">{user?.username}</span>
            </div>
            <div className="flex justify-between items-center py-3 border-b">
              <span className="font-medium text-gray-700">이메일</span>
              <span className="text-gray-600">{user?.email}</span>
            </div>
            <div className="flex justify-between items-center py-3 border-b">
              <span className="font-medium text-gray-700">계정 상태</span>
              <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm">
                활성화
              </span>
            </div>
          </div>

          {/* 액션 버튼 */}
          <div className="mt-6">
            <button
              onClick={() => router.push('/')}
              className="w-full px-4 py-2 bg-indigo-500 text-white rounded-md hover:bg-indigo-600 transition-colors"
            >
              홈으로
            </button>
          </div>
        </div>
      </div>
    </main>
  );
}
