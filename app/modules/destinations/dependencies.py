from typing import Annotated
from fastapi import Depends
from app.db.session import SessionDep
from app.modules.destinations.repository import DestinationRepository
from app.modules.destinations.service import DestinationService

def get_destination_service(session: SessionDep):
    return DestinationService(DestinationRepository(session))

DestinationServiceDep = Annotated[DestinationService, Depends(get_destination_service)]

