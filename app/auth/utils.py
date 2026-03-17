from passlib.hash import pbkdf2_sha256
from fastapi import HTTPException, status, Depends
import os
from dotenv import load_dotenv
from datetime import datetime, timezone, timedelta
from jose import jwt
from fastapi.security import OAuth2PasswordBearer


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


load_dotenv()


jwt_secret_key = os.getenv("JWT_SECRET")
jwt_algorithm = os.getenv("JWT_ALGORITHM")



def hash_password(password: str) -> str:
    return pbkdf2_sha256.hash(password)



def verify_password(password: str, hash: str) -> bool:
    return pbkdf2_sha256.verify(password, hash)


def create_access_token(data:dict)->str:
    payload = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    payload["exp"] = expire
    return jwt.encode(payload, jwt_secret_key, algorithm=jwt_algorithm)     


def verify_access_token(token:str)->dict:
    try:
        payload = jwt.decode(token, jwt_secret_key, algorithms=[jwt_algorithm])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token"
        )


def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = verify_access_token(token)
    return {
        "id": payload["sub"],
        "role": payload["role"]
    }


def require_role(required_role: str):
    def role_checker(current_user: dict = Depends(get_current_user)):
        if current_user["role"] != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        return current_user
    return role_checker