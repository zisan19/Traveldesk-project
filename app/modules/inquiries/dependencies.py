from typing import Annotated
from fastapi import Depends
from app.db.session import SessionDep
from app.modules.inquiries.repository import InquiryRepository
from app.modules.inquiries.service import InquiryService
from app.modules.destinations.repository import DestinationRepository

def get_inquiry_service(session: SessionDep):
    return InquiryService(InquiryRepository(session), DestinationRepository(session))

InquiryServiceDep = Annotated[InquiryService, Depends(get_inquiry_service)]

