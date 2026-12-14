from decimal import Decimal
from uuid import UUID
from fastapi import APIRouter, Query, status
from app.core.deps import CurrentUser, AdminUser
from app.modules.destinations.dependencies import DestinationServiceDep
from app.modules.destinations.schemas import DestinationCreate, DestinationUpdate, DestinationOut

router = APIRouter(prefix="/destinations", tags=["Destinations"])

@router.get("", response_model=list[DestinationOut])
async def list_destinations(
    user: CurrentUser, service: DestinationServiceDep,
    district: str | None = None, max_price: Decimal | None = Query(default=None, ge=0)
):
    return await service.list(user["agency_id"], district, max_price)

@router.post("", response_model=DestinationOut, status_code=status.HTTP_201_CREATED)
async def create_destination(data: DestinationCreate, user: AdminUser, service: DestinationServiceDep):
    return await service.create(user["agency_id"], data)

@router.get("/{destination_id}", response_model=DestinationOut)
async def get_destination(destination_id: UUID, user: CurrentUser, service: DestinationServiceDep):
    from app.core.exceptions import NotFoundError
    item = await service.repo.get(user["agency_id"], destination_id)
    if not item:
        raise NotFoundError("Destination")
    return item

@router.patch("/{destination_id}", response_model=DestinationOut)
async def update_destination(destination_id: UUID, data: DestinationUpdate, user: AdminUser, service: DestinationServiceDep):
    return await service.update(user["agency_id"], destination_id, data)

@router.delete("/{destination_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_destination(destination_id: UUID, user: AdminUser, service: DestinationServiceDep):
    await service.delete(user["agency_id"], destination_id)

