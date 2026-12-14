from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.inquiries.models import Inquiry

class InquiryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list(self, agency_id, status=None):
        query = select(Inquiry).where(Inquiry.agency_id == agency_id)
        if status:
            query = query.where(Inquiry.status == status)
        result = await self.session.execute(query.order_by(Inquiry.created_at.desc()))
        return result.scalars().all()

    async def get(self, agency_id, inquiry_id):
        result = await self.session.execute(select(Inquiry).where(
            Inquiry.id == inquiry_id, Inquiry.agency_id == agency_id
        ))
        return result.scalar_one_or_none()

    async def create(self, agency_id, data):
        item = Inquiry(agency_id=agency_id, **data)
        self.session.add(item)
        await self.session.flush()
        return item

