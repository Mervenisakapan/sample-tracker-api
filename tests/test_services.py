import  pytest
from src.services import SampleService
from src.schemas import SampleRecord, SampleUpdate
from src.exceptions import DuplicateSampleError, SampleNotFoundError

@pytest.fixture()
def service():
    return SampleService()

def test_add_and_get_sample(service):
    record = SampleRecord(
        sample_code = "LAB-001",
        sample_type = "serum",
        measurement_value = 12.5,
    )
    service.add_sample(record)
    fetched = service.get_sample("LAB-001") 
    assert fetched.sample_code == "LAB-001"


def test_add_duplicate_raises_error(service):
        record = SampleRecord(
               sample_code = "LAB-001",
               sample_type = "serum",
               measurement_value = 12.5,
           )
        service.add_sample(record) 
        with pytest.raises(DuplicateSampleError):
                service.add_sample(record) 

def test_list_samples_with_status_filters(service):
        record1 = SampleRecord(
              sample_code = "LAB-001", 
              sample_type = "serum", 
              measurement_value = 12.5
        )
        service.add_sample(record1)
        record2 = SampleRecord(
              sample_code = "LAB-002", 
              sample_type = "serum", 
              measurement_value = 12.5,
              status="analyzed"
        )
        service.add_sample(record2)     

        assert len(service.list_samples()) == 2
        assert len(service.list_samples (status="analyzed")) == 1  

def test_update_sample(service):
      record = SampleRecord(
                     sample_code = "LAB-001",
                     sample_type = "serum",
                     measurement_value = 12.5,
                 )
      service.add_sample(record) 

      degisiklik = SampleUpdate(
            measurement_value=25.0
            )
      updated = service.update_sample(
             "LAB-001", degisiklik
      )
      assert updated.measurement_value == 25.0

def test_delete_sample(service):
      record = SampleRecord(
            sample_code = "LAB-001",
            sample_type = "serum",
            measurement_value = 12.5,
      )
      service.add_sample(record) 
      service.delete_sample("LAB-001")
      with pytest.raises(SampleNotFoundError):
                      service.get_sample ("LAB-001")

