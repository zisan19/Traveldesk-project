from fastapi import APIRouter, status
from app.modules.auth.dependencies import AuthServiceDep
from app.modules.auth.schemas import RegisterRequest, LoginRequest, TokenOut

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(data: RegisterRequest, service: AuthServiceDep):
    return await service.register(data)

@router.post("/login", response_model=TokenOut)
async def login(data: LoginRequest, service: AuthServiceDep):
    return await service.login(data.email, data.password)

