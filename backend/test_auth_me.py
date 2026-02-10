"""
간단한 /api/auth/me 엔드포인트 테스트 스크립트
실제 테스트는 pytest로 작성하는 것을 권장합니다.
"""
import requests

BASE_URL = "http://localhost:8000"

def test_auth_flow():
    """회원가입 -> 로그인 -> /me 호출 플로우 테스트"""

    # 1. 회원가입
    print("1. 회원가입...")
    register_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=register_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 201:
        print(f"   User created: {response.json()}")
    else:
        print(f"   Error: {response.json()}")
        # 이미 존재하는 사용자일 경우 계속 진행

    # 2. 로그인
    print("\n2. 로그인...")
    login_data = {
        "username_or_email": "testuser",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        token_data = response.json()
        access_token = token_data["access_token"]
        print(f"   Token: {access_token[:50]}...")
    else:
        print(f"   Error: {response.json()}")
        return

    # 3. /me 엔드포인트 호출 (토큰 포함)
    print("\n3. 현재 사용자 정보 조회 (토큰 포함)...")
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    response = requests.get(f"{BASE_URL}/api/auth/me", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        user_data = response.json()
        print(f"   User: {user_data}")
    else:
        print(f"   Error: {response.json()}")

    # 4. /me 엔드포인트 호출 (토큰 없음 - 에러 테스트)
    print("\n4. 토큰 없이 호출 (401 에러 예상)...")
    response = requests.get(f"{BASE_URL}/api/auth/me")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")

    # 5. /me 엔드포인트 호출 (잘못된 토큰 - 에러 테스트)
    print("\n5. 잘못된 토큰으로 호출 (401 에러 예상)...")
    headers = {
        "Authorization": "Bearer invalid_token_here"
    }
    response = requests.get(f"{BASE_URL}/api/auth/me", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")


if __name__ == "__main__":
    print("=" * 60)
    print("Auth /me Endpoint Test")
    print("=" * 60)
    print("\n서버가 http://localhost:8000 에서 실행 중이어야 합니다.\n")

    try:
        test_auth_flow()
        print("\n" + "=" * 60)
        print("테스트 완료!")
        print("=" * 60)
    except requests.exceptions.ConnectionError:
        print("\nError: 서버에 연결할 수 없습니다.")
        print("백엔드 서버가 실행 중인지 확인하세요:")
        print("cd backend && .venv\\Scripts\\activate && uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\nError: {e}")
