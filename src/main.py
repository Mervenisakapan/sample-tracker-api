from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from src.database import Base, engine, get_db
from src.db_service import PostgresSampleService
from src.exceptions import DuplicateSampleError, SampleNotFoundError
from src.models import SampleModel  # noqa: F401
from src.schemas import SampleRecord, SampleUpdate

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/samples", status_code=201)
def create_sample(record: SampleRecord, db: Session = Depends(get_db)):
    service = PostgresSampleService(db)
    try:
        return service.add_sample(record)
    except DuplicateSampleError as exc:
        raise HTTPException(status_code=409, detail=str(exc))


@app.get("/samples")
def list_samples(status: str | None = None, db: Session = Depends(get_db)):
    service = PostgresSampleService(db)
    return service.list_samples(status=status)


@app.get("/samples/{sample_code}")
def get_sample(sample_code: str, db: Session = Depends(get_db)):
    service = PostgresSampleService(db)
    try:
        return service.get_sample(sample_code)
    except SampleNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.patch("/samples/{sample_code}")
def update_sample(sample_code: str, updates: SampleUpdate, db: Session = Depends(get_db)):
    service = PostgresSampleService(db)
    try:
        return service.update_sample(sample_code, updates)
    except SampleNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.delete("/samples/{sample_code}")
def delete_sample(sample_code: str, db: Session = Depends(get_db)):
    service = PostgresSampleService(db)
    try:
        return service.delete_sample(sample_code)
    except SampleNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))