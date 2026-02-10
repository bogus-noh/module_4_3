'use client';

import { createContext, useState, useEffect, ReactNode } from 'react';

// 사용자 타입 정의
export interface User {
  id: number;
  username: string;
  email: string;
  created_at: string;
}

// AuthContext 타입 정의
interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  login: (token: string) => Promise<void>;
  logout: () => void;
}

// Context 생성
export const AuthContext = createContext<AuthContextType | undefined>(undefined);

// Provider Props
interface AuthProviderProps {
  children: ReactNode;
}

// AuthProvider 컴포넌트
export function AuthProvider({ children }: AuthProviderProps) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // 사용자 정보 조회 함수
  const fetchUserInfo = async (token: string): Promise<User | null> => {
    try {
      const res = await fetch('/api/auth/me', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (!res.ok) {
        // 토큰이 유효하지 않으면 localStorage에서 삭제
        localStorage.removeItem('access_token');
        return null;
      }

      const userData = await res.json();
      return userData;
    } catch (error) {
      console.error('Failed to fetch user info:', error);
      localStorage.removeItem('access_token');
      return null;
    }
  };

  // 로그인 함수
  const login = async (token: string) => {
    // 토큰 저장
    localStorage.setItem('access_token', token);

    // 사용자 정보 조회
    const userData = await fetchUserInfo(token);
    if (userData) {
      setUser(userData);
    }
  };

  // 로그아웃 함수
  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('remember_me');
    setUser(null);
  };

  // 페이지 로드 시 자동 인증 확인
  useEffect(() => {
    const initAuth = async () => {
      const token = localStorage.getItem('access_token');

      if (token) {
        const userData = await fetchUserInfo(token);
        if (userData) {
          setUser(userData);
        }
      }

      setIsLoading(false);
    };

    initAuth();
  }, []);

  // Context 값
  const value: AuthContextType = {
    user,
    isLoading,
    isAuthenticated: !!user,
    login,
    logout,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
