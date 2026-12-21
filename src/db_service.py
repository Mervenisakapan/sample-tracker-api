from logging import getLogger
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.exceptions import DuplicateSampleError, SampleNotFoundError
from src.models import SampleModel
from src.schemas import SampleRecord, SampleUpdate

logger = getLogger(__name__)


class PostgresSampleService:
    def __init__(self, db: Session):
        self.db = db

    def add_sample(self, record: SampleRecord) -> SampleRecord:
        existing = self.db.get(SampleModel, record.sample_code)
        if existing is not None:
            raise DuplicateSampleError(f"Sample with code {record.sample_code} already exists.")

        db_sample = SampleModel(**record.model_dump())
        self.db.add(db_sample)
        self.db.commit()
        self.db.refresh(db_sample)
        logger.info(f"Sample added to DB: {db_sample.sample_code}")
        return SampleRecord.model_validate(db_sample, from_attributes=True)

    def get_sample(self, sample_code: str) -> SampleRecord:
        code = sample_code.strip().upper()
        db_sample = self.db.get(SampleModel, code)
        if db_sample is None:
            raise SampleNotFoundError(f"Sample with code {code} not found.")
        return SampleRecord.model_validate(db_sample, from_attributes=True)

    def list_samples(self, status: str | None = None) -> list[SampleRecord]:
        stmt = select(SampleModel)
        if status:
            stmt = stmt.where(SampleModel.status == status)
        rows = self.db.scalars(stmt).all()
        return [SampleRecord.model_validate(row, from_attributes=True) for row in rows]

    def update_sample(self, sample_code: str, updates: SampleUpdate) -> SampleRecord:
        code = sample_code.strip().upper()
        db_sample = self.db.get(SampleModel, code)
        if db_sample is None:
            raise SampleNotFoundError(f"Sample with code {code} not found.")

        existing_data = SampleRecord.model_validate(db_sample, from_attributes=True).model_dump()
        update_data = updates.model_dump(exclude_unset=True)
        existing_data.update(update_data)
        SampleRecord(**existing_data)

        for field, value in update_data.items():
            setattr(db_sample, field, value)

        self.db.commit()
        self.db.refresh(db_sample)
        logger.info(f"Sample updated in DB: {code}")
        return SampleRecord.model_validate(db_sample, from_attributes=True)

    def delete_sample(self, sample_code: str) -> SampleRecord:
        code = sample_code.strip().upper()
        db_sample = self.db.get(SampleModel, code)
        if db_sample is None:
            raise SampleNotFoundError(f"Sample with code {code} not found.")

        deleted = SampleRecord.model_validate(db_sample, from_attributes=True)
        self.db.delete(db_sample)
        self.db.commit()
        logger.info(f"Sample deleted from DB: {code}")
        return deleted