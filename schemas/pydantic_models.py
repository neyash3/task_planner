from pydantic import BaseModel


class TaskModel(BaseModel):
  task_name: str
  description: str
  status: str

class TaskSchema(BaseModel):
  id: int
  task_name: str
  description: str
  status: str

  model_config = {'from_attributes': True}