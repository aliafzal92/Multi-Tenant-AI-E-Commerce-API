from sqlmodel import Session, select
from app.users.models import User
from app.users.schemas import UserRegister, UserLogin, UserResponse
from app.auth.utils import hash_password, verify_password, create_access_token
from fastapi import HTTPException, status


def register(user_data: UserRegister, session: Session) -> UserResponse:

    existing_user = session.exec(select(User).where(User.email == user_data.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password),
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    return UserResponse.model_validate(user)




def login(user_data: UserLogin, session:Session)->dict:
    user = session.exec(select(User).where(User.email == user_data.email)).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    token = create_access_token(data={
        "sub": str(user.id),
        "role": user.role
    })

    return {"access_token": token, "token_type": "bearer"}