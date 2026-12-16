from src.exceptions import DuplicateSampleError, SampleNotFoundError
from src.schemas import SampleRecord
from src.schemas import SampleUpdate
from logging import getLogger


logger = getLogger(__name__)


class SampleService:
   def  __init__(self):
        self.samples: dict[str, SampleRecord] = {}
   def  add_sample(self, record: SampleRecord) -> SampleRecord:
        if record.sample_code in self.samples:  
            raise DuplicateSampleError(f"Sample with code {record.sample_code} already exists.")       
        self.samples[record.sample_code] = record
        logger.info(f"Sample added: {record.sample_code}")
        return record

   def get_sample(self, sample_code: str) -> SampleRecord:
        code = sample_code.strip().upper()
        if code not in self.samples:
            raise SampleNotFoundError("Sample with code {code} not found.")                    
        return self.samples[code]
    
   def list_samples(self, status: str | None = None):
       if status:
               return [sample for sample in self.samples.values() if sample.status == status]
       return list(self.samples.values())
   
   def delete_sample(self, sample_code: str):
        code = sample_code.strip().upper()
        if code not in self.samples:
                raise SampleNotFoundError(f"Sample with code {code} not found.")
        logger.info(f"Sample deleted: {code}")
        return self.samples.pop(code)

   def update_sample(self, sample_code: str, updates: SampleUpdate):
        existing = self.get_sample(sample_code)
        existing_data = existing.model_dump()
        update_data = updates.model_dump(exclude_unset=True)
        existing_data.update(update_data)
        
        updated = SampleRecord(**existing_data)
        self.samples[updated.sample_code] = updated
        logger.info(f"Sample updated: {sample_code} with updates: {update_data}")
        return updated