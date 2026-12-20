from fastapi import FastAPI, HTTPException
from src.services import SampleService
from src.schemas import SampleRecord, SampleUpdate
from src.exceptions import DuplicateSampleError, SampleNotFoundError

app = FastAPI()
service = SampleService()

@app.post("/samples", status_code=201)
async def create_sample(record: SampleRecord):
    try:
      return  service.add_sample(record)
    except DuplicateSampleError as exc:
       raise HTTPException(status_code=409, detail=str(exc))
     

@app.get("/health")
async def root():
    return {"status": "ok"}

@app.get("/samples")
async def list_samples(status: str | None = None):
   return service.list_samples(status=status)

@app.get("/samples/{sample_code}")
async def get_sample(sample_code: str):
    try:
      return service.get_sample(sample_code)
    except SampleNotFoundError as exc:
      raise HTTPException(status_code=404, detail=str(exc))   

@app.delete("/samples/{sample_code}")
async def delete_sample(sample_code: str):
    try:
       return service.delete_sample(sample_code)
    except SampleNotFoundError as exc:
       raise HTTPException(status_code=404, detail=str(exc))

@app.patch("/sample/{sample_code}")
async def update_sample(sample_code: str, updates: SampleUpdate):
    try:
       return service.update_sample(sample_code, updates)
    except SampleNotFoundError as exc:
       raise HTTPException(status_code=404, detail=str(exc))     
    
      
   