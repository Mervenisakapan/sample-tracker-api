from datetime import datetime, timezone
from sqlalchemy import DateTime, Float, String
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base


class SampleModel(Base):
    __tablename__ = "samples"

    sample_code: Mapped[str] = mapped_column(String(50), primary_key=True)
    sample_type: Mapped[str] = mapped_column(String(100), nullable=False)
    measurement_value: Mapped[float] = mapped_column(Float, nullable=False)
    unit: Mapped[str] = mapped_column(String(50), nullable=False, default="mg/L")
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    notes: Mapped[str | None] = mapped_column(String(250), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
class UserModel(Base):
    __tablename__ = "users"
    
    username: Mapped[str] = mapped_column(String(50), primary_key=True) 

    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)