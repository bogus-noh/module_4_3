// API 호출 유틸리티 함수

// 인증 헤더를 포함한 fetch 함수
function getAuthHeaders(): HeadersInit {
  const token = localStorage.getItem('access_token');
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  return headers;
}

export async function fetchApi<T>(endpoint: string, authenticated: boolean = false): Promise<T> {
  const headers = authenticated ? getAuthHeaders() : undefined;
  const res = await fetch(`/api${endpoint}`, { headers });

  if (!res.ok) {
    const errorData = await res.json().catch(() => ({}));
    const message = errorData.detail || 'API 호출 실패';
    throw new Error(message);
  }

  return res.json();
}

export async function postApi<T>(endpoint: string, data: object, authenticated: boolean = false): Promise<T> {
  const headers = authenticated ? getAuthHeaders() : { 'Content-Type': 'application/json' };
  const res = await fetch(`/api${endpoint}`, {
    method: 'POST',
    headers,
    body: JSON.stringify(data),
  });

  if (!res.ok) {
    const errorData = await res.json().catch(() => ({}));
    const message = errorData.detail || 'API 호출 실패';
    throw new Error(message);
  }

  return res.json();
}

export async function putApi<T>(endpoint: string, data: object, authenticated: boolean = false): Promise<T> {
  const headers = authenticated ? getAuthHeaders() : { 'Content-Type': 'application/json' };
  const res = await fetch(`/api${endpoint}`, {
    method: 'PUT',
    headers,
    body: JSON.stringify(data),
  });

  if (!res.ok) {
    const errorData = await res.json().catch(() => ({}));
    const message = errorData.detail || 'API 호출 실패';
    throw new Error(message);
  }

  return res.json();
}

export async function deleteApi(endpoint: string, authenticated: boolean = false): Promise<void> {
  const headers = authenticated ? getAuthHeaders() : undefined;
  const res = await fetch(`/api${endpoint}`, {
    method: 'DELETE',
    headers,
  });

  if (!res.ok) {
    const errorData = await res.json().catch(() => ({}));
    const message = errorData.detail || 'API 호출 실패';
    throw new Error(message);
  }
}
