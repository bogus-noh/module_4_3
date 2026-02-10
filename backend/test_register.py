"""
회원가입 API 테스트 스크립트
"""
import sys
import io
import requests
import json

# 윈도우 콘솔 인코딩 문제 해결
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

BASE_URL = "http://localhost:8000"

def test_register_success():
    """정상적인 회원가입 테스트"""
    print("\n=== 1. 정상 회원가입 테스트 ===")

    import random
    rand_num = random.randint(1000, 9999)

    data = {
        "username": f"testuser{rand_num}",
        "email": f"test{rand_num}@example.com",
        "password": "password123"
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    assert "id" in response.json(), "Response should contain 'id'"
    assert response.json()["username"] == f"testuser{rand_num}"
    assert response.json()["email"] == f"test{rand_num}@example.com"
    assert "password" not in response.json(), "Response should not contain password"
    print("✓ 테스트 통과")

    # 다음 테스트를 위해 이메일과 사용자명 저장
    return data["email"], data["username"]


def test_register_duplicate_email(existing_email):
    """이메일 중복 테스트"""
    print("\n=== 2. 이메일 중복 테스트 ===")

    data = {
        "username": "testuser2",
        "email": existing_email,  # 이미 사용 중
        "password": "password123"
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

    assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    assert "이메일" in response.json()["detail"]
    print("✓ 테스트 통과")


def test_register_duplicate_username(existing_username):
    """사용자명 중복 테스트"""
    print("\n=== 3. 사용자명 중복 테스트 ===")

    data = {
        "username": existing_username,  # 이미 사용 중
        "email": "test2@example.com",
        "password": "password123"
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

    assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    assert "사용자명" in response.json()["detail"]
    print("✓ 테스트 통과")


def test_register_invalid_email():
    """잘못된 이메일 형식 테스트"""
    print("\n=== 4. 잘못된 이메일 형식 테스트 ===")

    data = {
        "username": "testuser3",
        "email": "invalid-email",  # 잘못된 형식
        "password": "password123"
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

    assert response.status_code == 422, f"Expected 422, got {response.status_code}"
    print("✓ 테스트 통과")


def test_register_short_password():
    """짧은 비밀번호 테스트"""
    print("\n=== 5. 짧은 비밀번호 테스트 ===")

    data = {
        "username": "testuser4",
        "email": "test4@example.com",
        "password": "12345"  # 6자 미만
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

    assert response.status_code == 422, f"Expected 422, got {response.status_code}"
    print("✓ 테스트 통과")


def test_register_short_username():
    """짧은 사용자명 테스트"""
    print("\n=== 6. 짧은 사용자명 테스트 ===")

    data = {
        "username": "ab",  # 3자 미만
        "email": "test5@example.com",
        "password": "password123"
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

    assert response.status_code == 422, f"Expected 422, got {response.status_code}"
    print("✓ 테스트 통과")


if __name__ == "__main__":
    try:
        print("=== 회원가입 API 테스트 시작 ===")

        email, username = test_register_success()
        test_register_duplicate_email(email)
        test_register_duplicate_username(username)
        test_register_invalid_email()
        test_register_short_password()
        test_register_short_username()

        print("\n=== 모든 테스트 통과 ✓ ===")

    except AssertionError as e:
        print(f"\n✗ 테스트 실패: {e}")
    except requests.exceptions.ConnectionError:
        print("\n✗ 서버에 연결할 수 없습니다. 서버가 실행 중인지 확인하세요.")
    except Exception as e:
        print(f"\n✗ 예상치 못한 오류: {e}")
