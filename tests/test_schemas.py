import pytest
from pydantic import ValidationError
from src.schemas import SampleRecord
from src.schemas import SampleUpdate
from datetime import datetime

def test_valid_sample_record():
    record = SampleRecord(
        sample_code="LAB-001",
        sample_type="serum",
        measurement_value=12.5,
        unit="mg/L",
    )
    assert record.sample_code == "LAB-001"
    assert record.measurement_value == 12.5
    
def test_default_status_and_created_at():
    record = SampleRecord(
        sample_code="LAB-001",
        sample_type="serum",
        measurement_value=12.5,
        unit="mg/L",
    )
    assert record.status == "pending"
    assert isinstance(record.created_at, datetime)

def test_invalid_status_raises_error():
        with pytest.raises(ValidationError):
            SampleRecord(
                status="gecersiz",
                sample_code="LAB-003", 
                sample_type="serum", 
                measurement_value=12.5
            )

def test_notes_too_long_raises_error():
        with pytest.raises(ValidationError):
            SampleRecord(
                notes="a" * 251,  
                sample_code="LAB-003", 
                sample_type="serum", 
                measurement_value=12.5
            )           

def test_sample_update_partial():
        update = SampleUpdate(
            status="analyzed",
        )
        assert update.model_dump(exclude_none=True) == {"status": "analyzed"}


def test_sample_update_negative_measurement_raises_error():
    with pytest.raises(ValidationError):
        SampleUpdate(
            measurement_value=-5.0,
        ) 
        
def test_empty_sample_code_raises_error():
    with pytest.raises(ValidationError):
            SampleRecord(
            sample_code="   ",
            sample_type="serum",
            measurement_value=12.5,
    )


def test_non_positive_measurement_raises_error():
    with pytest.raises(ValidationError):
        SampleRecord(
        sample_code="LAB-002",
        sample_type="serum",
        measurement_value=0,
    )

def test_sample_code_normalized_to_uppercase():
    record = SampleRecord(
        sample_code="lab-005",
        sample_type="serum",
        measurement_value=12.5,
    )
    assert record.sample_code == "LAB-005"
def test_sample_code_without_lab_prefix_raises_error():
    with pytest.raises(ValidationError):
        SampleRecord(
            sample_code="ABC-001",
            sample_type="serum",
            measurement_value=12.5,
        )
def test_rejected_without_notes_raises_error():
    with pytest.raises(ValidationError):
        SampleRecord(
            sample_code="LAB-006",
            sample_type="serum",
            measurement_value=12.5,
            status="rejected",
        )        