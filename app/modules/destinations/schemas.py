from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

class DestinationCreate(BaseModel):
    name: str = Field(min_length=2, max_length=180)
    district: str = Field(min_length=2, max_length=100)
    description: str = ""
    duration_days: int = Field(gt=0)
    base_price: Decimal = Field(ge=0)

class DestinationUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=180)
    district: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = None
    duration_days: int | None = Field(default=None, gt=0)
    base_price: Decimal | None = Field(default=None, ge=0)
    is_active: bool | None = None

class DestinationOut(BaseModel):
    id: str
    name: str
    district: str
    description: str
    duration_days: int
    base_price: Decimal
    is_active: bool
    model_config = ConfigDict(from_attributes=True)

