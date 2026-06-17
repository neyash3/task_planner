from schema import Task
import pytest

def test_validate_status():
  with pytest.raises(ValueError):
    Task(task_name="Finish chapter one",status="Getting to it")
    Task(task_name="Finish chapter one",status=1234)
    Task(task_name="Finish chapter one", status=["To do"])

def test_validate_name():
  with pytest.raises(TypeError):
    Task(task_name=None)
    Task(task_name=1234)
    Task(task_name=["Read a book"])
  with pytest.raises(ValueError):
    Task()
    Task(task_name='')

def test_validate_description():
  with pytest.raises(TypeError):
    Task(task_name="Cook dinner",description=1234)
    Task(task_name="Cook dinner", description=[])
    Task(task_name="Cook dinner", description=None)