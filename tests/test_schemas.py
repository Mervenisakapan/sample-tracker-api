import pytest
from pydantic import ValidationError

from src.schemas import SampleRecord


def test_valid_sample_record():
    record = SampleRecord(
        sample_code="LAB-001",
        sample_type="serum",
        measurement_value=12.5,
        unit="mg/L",
    )
    assert record.sample_code == "LAB-001"
    assert record.measurement_value == 12.5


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