import os
from dotenv import load_dotenv
from fastapi import FastAPI, Response, status
from database import initialize_db, get_all_tasks, get_task, add_task, update_task, delete_task
from schemas.exceptions import NotFoundError, TaskValidationError
from schemas.pydantic_models import TaskModel, TaskSchema

load_dotenv()
URI = os.getenv('URI')

app = FastAPI()
initialize_db(URI)

@app.get("/tasks/", status_code=200)
async def read_tasks() -> list[TaskSchema]:
  return get_all_tasks()

@app.get("/tasks/{task_id}", status_code=200)
async def read_task(task_id, response: Response) -> TaskSchema:
  try:
    return get_task(task_id)
  except NotFoundError as e:
    response.status_code = status.HTTP_404_NOT_FOUND
    return e.as_dict()

@app.post("/tasks/", status_code=201)
async def create_task(task: TaskModel, response: Response) -> TaskSchema:
  try:
    return add_task(task)
  except TaskValidationError as e:
    response.status_code = status.HTTP_400_BAD_REQUEST
    return e.as_dict()

@app.put("/tasks/{task_id}")
async def alter_task(task_id: int, task: TaskModel) -> TaskSchema:
  return update_task(task_id, task)

@app.delete("/tasks/{task_id}", status_code=200)
async def remove_task(task_id: int, response: Response) -> TaskSchema:
  try:
    return delete_task(task_id)
  except NotFoundError as e:
    response.status_code = status.HTTP_404_NOT_FOUND
    return e.as_dict()
