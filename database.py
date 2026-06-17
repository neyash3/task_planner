from pydantic import ValidationError
from sqlalchemy import create_engine, select, update, delete, Engine
from sqlalchemy.orm import sessionmaker, Session as SessionType
from schemas.pydantic_models import TaskModel, TaskSchema
from schemas.table_schema import Base, Task
from schemas.exceptions import NotFoundError, TaskValidationError

engine: Engine
Session: sessionmaker[SessionType]

def initialize_db(uri) -> None:
  global engine
  global Session
  engine = create_engine(uri, echo=True)
  Base.metadata.create_all(bind = engine)
  Session = sessionmaker(bind=engine)

def add_task(record: TaskModel) -> TaskSchema:
  try:
    task = Task(
      task_name=record.task_name,
      description=record.description,
      status=record.status
    )
  except (ValueError, TypeError) as e:
    raise TaskValidationError(f"Task failed validation: {e}", 400)

  with Session() as session:
    session.add(task)
    session.commit()

    return TaskSchema.model_validate(task)


def update_task(task_id: int, record: TaskModel) -> TaskSchema:
  stmt = update(Task).where(Task.id == task_id).values(
    task_name = record.task_name,
    description = record.description,
    status = record.status
  )
  with Session() as session:
    session.execute(stmt)
    session.commit()
    return TaskSchema.model_validate(session.get(Task,task_id))

def get_all_tasks() -> list[TaskSchema]:
  stmt = select(Task)
  with Session() as session:
    result = session.scalars(stmt).all()
  return [TaskSchema.model_validate(task) for task in result]

def get_task(task_id:int) -> TaskSchema:
  try:
    stmt = select(Task).where(Task.id == task_id)
    with Session() as session:
      result = session.scalar(stmt)
      return TaskSchema.model_validate(result)
  except ValidationError:
    raise NotFoundError(f"Task with id {task_id} not found!", 404)

def delete_task(task_id: int) -> TaskSchema:
  task = get_task(task_id)
  stmt = delete(Task).where(Task.id == task_id)
  with Session() as session:
    session.execute(stmt)
    session.commit()
    return TaskSchema.model_validate(task)