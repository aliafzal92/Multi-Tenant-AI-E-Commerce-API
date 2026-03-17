from fastapi import APIRouter
from app.auth import service
from app.users.schemas import UserRegister, UserLogin, UserResponse
from app.config.database import SessionDep


auth_router = APIRouter(prefix="/auth", tags=["Auth"])


@auth_router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserRegister, session: SessionDep):
    return service.register(user_data, session)


@auth_router.post("/login")
def login(user_data: UserLogin, session: SessionDep):
    return service.login(user_data, session)
