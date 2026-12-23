from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
from typing import Literal
from datetime import datetime, timezone

class SampleRecord(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    sample_code: str = Field(..., min_length=1, max_length=50)
    sample_type : str = Field(..., min_length=1)
    measurement_value: float = Field(..., gt=0)
    unit: str = Field(default="mg/L", min_length=1)

    status: Literal["pending", "analyzed","rejected"]  = Field(default="pending")

    notes: str|None = Field(default=None, max_length=250)

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator("sample_code")
    @classmethod
    def validate_sample_code(cls, value: str) -> str:                             
        value = value.strip().upper() 
        if not value.startswith("LAB-"):
            raise ValueError("sample_code must start with 'LAB-'")
        return value
    
    @model_validator(mode="after")
    def check_rejected_requires_notes(self):
        if self.status == "rejected" and not self.notes:
            raise ValueError("notes is required when status is 'rejected'")
        return self

class SampleUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    sample_type : str|None = Field(default=None, min_length=1)
    measurement_value: float|None = Field(default=None, gt=0)
    unit: str|None = Field(default=None, min_length=1)

    status: Literal["pending", "analyzed","rejected"]|None  = Field(default=None)

    notes: str|None = Field(default=None, max_length=250)

class UserCredentials(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)

  
    password: str = Field(..., min_length=6)
