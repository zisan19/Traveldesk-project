from app.core.exceptions import NotFoundError
from app.modules.inquiries.repository import InquiryRepository
from app.modules.destinations.repository import DestinationRepository

class InquiryService:
    def __init__(self, repo: InquiryRepository, destination_repo: DestinationRepository):
        self.repo = repo
        self.destination_repo = destination_repo

    async def create(self, agency_id, data):
        payload = data.model_dump()
        destination_id = payload.get("destination_id")
        if destination_id and not await self.destination_repo.get(agency_id, destination_id):
            raise NotFoundError("Destination")
        return await self.repo.create(agency_id, payload)

    async def list(self, agency_id, status=None):
        return await self.repo.list(agency_id, status)

    async def update_status(self, agency_id, inquiry_id, status):
        item = await self.repo.get(agency_id, inquiry_id)
        if not item:
            raise NotFoundError("Inquiry")
        item.status = status
        await self.repo.session.flush()
        return item

