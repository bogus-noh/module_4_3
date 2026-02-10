"""
인증 관련 API 엔드포인트
회원가입, 로그인 등 인증 기능 제공
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.schemas.auth import LoginRequest, TokenResponse
from app.utils.security import hash_password, verify_password, create_access_token, decode_token

router = APIRouter(prefix="/api/auth", tags=["auth"])
security = HTTPBearer()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    회원가입 엔드포인트

    Args:
        user_data: 회원가입 정보 (username, email, password)
        db: 데이터베이스 세션

    Returns:
        UserResponse: 생성된 사용자 정보 (비밀번호 제외)

    Raises:
        HTTPException 400: 이메일 또는 사용자명 중복
    """
    # 이메일 중복 체크
    existing_user_by_email = db.query(User).filter(User.email == user_data.email).first()
    if existing_user_by_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="이미 등록된 이메일입니다."
        )

    # 사용자명 중복 체크
    existing_user_by_username = db.query(User).filter(User.username == user_data.username).first()
    if existing_user_by_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="이미 사용 중인 사용자명입니다."
        )

    # 비밀번호 해싱
    hashed_password = hash_password(user_data.password)

    # 새 사용자 생성
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password
    )

    # DB에 저장
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/login", response_model=TokenResponse)
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    """
    로그인 엔드포인트

    Args:
        credentials: 로그인 정보 (username_or_email, password)
        db: 데이터베이스 세션

    Returns:
        TokenResponse: JWT 액세스 토큰 및 토큰 타입

    Raises:
        HTTPException 401: 잘못된 자격증명 (사용자를 찾을 수 없거나 비밀번호 불일치)
    """
    # username 또는 email로 사용자 조회
    user = db.query(User).filter(
        (User.username == credentials.username_or_email) |
        (User.email == credentials.username_or_email)
    ).first()

    # 사용자를 찾을 수 없음
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="잘못된 사용자명 또는 비밀번호입니다.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # 비밀번호 검증
    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="잘못된 사용자명 또는 비밀번호입니다.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # JWT 토큰 생성 (sub에 사용자 ID 포함)
    access_token = create_access_token(data={"sub": str(user.id)})

    return TokenResponse(access_token=access_token, token_type="bearer")


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """
    현재 인증된 사용자를 반환하는 의존성 함수

    Args:
        credentials: HTTP Bearer 토큰
        db: 데이터베이스 세션

    Returns:
        User: 인증된 사용자 객체

    Raises:
        HTTPException 401: 토큰이 없거나 유효하지 않음
        HTTPException 401: 사용자를 찾을 수 없음
    """
    # Authorization 헤더에서 토큰 추출
    token = credentials.credentials

    # 토큰 디코딩 및 검증
    payload = decode_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="유효하지 않거나 만료된 토큰입니다.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # 페이로드에서 사용자 ID 추출
    user_id_str = payload.get("sub")
    if user_id_str is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="토큰에 사용자 정보가 없습니다.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        user_id = int(user_id_str)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="토큰 형식이 올바르지 않습니다.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # DB에서 사용자 조회
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="사용자를 찾을 수 없습니다.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """
    현재 인증된 사용자 정보 조회 엔드포인트

    Args:
        current_user: get_current_user 의존성으로 주입된 현재 사용자

    Returns:
        UserResponse: 현재 사용자 정보 (비밀번호 제외)

    Raises:
        HTTPException 401: 토큰이 없거나 유효하지 않음 (get_current_user에서 발생)
    """
    return current_user
