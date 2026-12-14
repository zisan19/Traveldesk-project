from uuid import UUID
from fastapi import APIRouter, status
from app.core.deps import CurrentUser, AdminUser
from app.modules.inquiries.dependencies import InquiryServiceDep
from app.modules.inquiries.schemas import InquiryCreate, InquiryOut, InquiryStatusUpdate

router = APIRouter(prefix="/inquiries", tags=["Customer inquiries"])

@router.post("", response_model=InquiryOut, status_code=status.HTTP_201_CREATED)
async def create_inquiry(data: InquiryCreate, user: CurrentUser, service: InquiryServiceDep):
    return await service.create(user["agency_id"], data)

@router.get("", response_model=list[InquiryOut])
async def list_inquiries(user: CurrentUser, service: InquiryServiceDep, status_filter: str | None = None):
    return await service.list(user["agency_id"], status_filter)

@router.patch("/{inquiry_id}/status", response_model=InquiryOut)
async def update_inquiry_status(inquiry_id: UUID, data: InquiryStatusUpdate, user: AdminUser, service: InquiryServiceDep):
    return await service.update_status(user["agency_id"], inquiry_id, data.status)

