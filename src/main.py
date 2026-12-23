from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from src.database import Base, engine, get_db
from src.db_service import PostgresSampleService
from src.exceptions import DuplicateSampleError, SampleNotFoundError
from src.models import SampleModel, UserModel
from src.schemas import SampleRecord, SampleUpdate, UserCredentials
from src.auth import hash_password, verify_password, create_access_token, decode_access_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials




app = FastAPI()
Base.metadata.create_all(bind=engine)

security = HTTPBearer()

def get_current_user (credentials: HTTPAuthorizationCredentials = Depends(security))-> str:
    username = decode_access_token(credentials.credentials)

    if username is None:
        raise HTTPException (status_code=401, detail="Invalid or expired token") 
    return username

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/samples", status_code=201)
def create_sample(record: SampleRecord, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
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
def update_sample(sample_code: str, updates: SampleUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    
    service = PostgresSampleService(db) 
    try:
        return service.update_sample(sample_code, updates)
    except SampleNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.delete("/samples/{sample_code}")
def delete_sample(sample_code: str, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    service = PostgresSampleService(db)
    try:
        return service.delete_sample(sample_code)
    except SampleNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@app.post("/auth/register", status_code=201)
def register(creds: UserCredentials, db: Session = Depends(get_db)):

    existing = db.get(UserModel, creds.username)
    if existing is not None:
            raise HTTPException (status_code=409, detail="Username already exists")
    new_user = UserModel(username = creds.username, hashed_password = hash_password(creds.password))

    db.add(new_user) 
    db.commit()

    return {"username": creds.username, "message": "User registered"}

@app.post("/auth/login")
def login(creds: UserCredentials, db: Session = Depends(get_db)):
    user = db.get(UserModel, creds.username)
    if user is None or not verify_password(creds.password, user.hashed_password):
        raise HTTPException (status_code=401, detail="Invalid username or password") 
    token = create_access_token(user.username)

    return {"access_token": token, "token_type": "bearer"}




