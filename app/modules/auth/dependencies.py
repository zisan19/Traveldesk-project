from typing import Annotated
from fastapi import Depends
from app.db.session import SessionDep
from app.modules.auth.repository import AuthRepository
from app.modules.auth.service import AuthService

def get_auth_service(session: SessionDep) -> AuthService:
    return AuthService(AuthRepository(session))

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]

