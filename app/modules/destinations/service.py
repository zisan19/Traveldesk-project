from app.core.exceptions import NotFoundError
from app.modules.destinations.repository import DestinationRepository

class DestinationService:
    def __init__(self, repo: DestinationRepository):
        self.repo = repo

    async def list(self, agency_id, district=None, max_price=None):
        return await self.repo.list(agency_id, district, max_price)

    async def create(self, agency_id, data):
        return await self.repo.create(agency_id, data.model_dump())

    async def update(self, agency_id, destination_id, data):
        item = await self.repo.get(agency_id, destination_id)
        if not item:
            raise NotFoundError("Destination")
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(item, key, value)
        await self.repo.session.flush()
        return item

    async def delete(self, agency_id, destination_id):
        item = await self.repo.get(agency_id, destination_id)
        if not item:
            raise NotFoundError("Destination")
        await self.repo.delete(item)

