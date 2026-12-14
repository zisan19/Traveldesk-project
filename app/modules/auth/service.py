from app.core.exceptions import ConflictError, NotFoundError
from app.core.security import hash_password, verify_password, create_access_token
from app.modules.auth.repository import AuthRepository


class AuthService:
    def __init__(self, repo: AuthRepository):
        self.repo = repo

    async def register(self, data):
        if await self.repo.get_user_by_email(data.email):
            raise ConflictError("User", data.email)
        agency = await self.repo.create_agency(
            name=data.agency_name,
            brand_name=data.brand_name,
            contact_email=data.contact_email,
        )
        user = await self.repo.create_user(
            agency_id=agency.id,
            full_name=data.full_name,
            email=data.email,
            hashed_password=hash_password(data.password),
            role="admin",
        )
        return {
            "id": str(user.id),
            "agency_id": str(agency.id),
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role,
        }

    async def login(self, email: str, password: str):
        user = await self.repo.get_user_by_email(email)
        if (
            not user
            or not user.is_active
            or not verify_password(password, user.hashed_password)
        ):
            raise NotFoundError("User", email)
        token = create_access_token(str(user.id), str(user.agency_id), user.role)
        return {"access_token": token, "token_type": "bearer"}
