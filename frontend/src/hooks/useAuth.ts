import { useContext } from 'react';
import { AuthContext } from '@/contexts/AuthContext';

// useAuth 커스텀 훅
export function useAuth() {
  const context = useContext(AuthContext);

  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }

  return context;
}
