from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.destinations.models import Destination

class DestinationRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list(self, agency_id, district=None, max_price=None):
        query = select(Destination).where(
            Destination.agency_id == agency_id, Destination.is_active.is_(True)
        )
        if district:
            query = query.where(Destination.district.ilike(f"%{district}%"))
        if max_price is not None:
            query = query.where(Destination.base_price <= max_price)
        result = await self.session.execute(query.order_by(Destination.name))
        return result.scalars().all()

    async def get(self, agency_id, destination_id):
        result = await self.session.execute(select(Destination).where(
            Destination.id == destination_id, Destination.agency_id == agency_id
        ))
        return result.scalar_one_or_none()

    async def create(self, agency_id, data):
        item = Destination(agency_id=agency_id, **data)
        self.session.add(item)
        await self.session.flush()
        return item

    async def delete(self, item):
        await self.session.delete(item)

