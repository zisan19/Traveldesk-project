import uuid
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base, TimeStampMixin

class Agency(TimeStampMixin, Base):
    __tablename__ = "agencies"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(180))
    brand_name: Mapped[str] = mapped_column(String(180))
    logo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    contact_email: Mapped[str] = mapped_column(String(255), unique=True)
    subscription_status: Mapped[str] = mapped_column(String(30), default="trial")

