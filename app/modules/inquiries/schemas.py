from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict

class InquiryCreate(BaseModel):
    destination_id: UUID | None = None
    customer_name: str = Field(min_length=2, max_length=160)
    phone: str = Field(min_length=6, max_length=30)
    people_count: int = Field(gt=0)
    travel_date: str | None = None
    message: str = ""

class InquiryStatusUpdate(BaseModel):
    status: str = Field(pattern="^(new|contacted|confirmed|cancelled)$")

class InquiryOut(BaseModel):
    id: str
    destination_id: UUID | None
    customer_name: str
    phone: str
    people_count: int
    travel_date: str | None
    message: str
    status: str
    model_config = ConfigDict(from_attributes=True)

