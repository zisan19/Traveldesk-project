from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.agency_models import Agency
from app.modules.auth.models import User

class AuthRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_user_by_email(self, email: str):
        result = await self.session.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def create_agency(self, **data):
        agency = Agency(**data)
        self.session.add(agency)
        await self.session.flush()
        return agency

    async def create_user(self, **data):
        user = User(**data)
        self.session.add(user)
        await self.session.flush()
        return user

