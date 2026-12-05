from pydantic import BaseModel, ConfigDict, Field

class SampleRecord(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    sample_code: str = Field(..., min_length=1, max_length=50)
    sample_type : str = Field(..., min_length=1)
    measurement_value: float = Field(..., gt=0)
    unit: str = Field(default="mg/L", min_length=1)
