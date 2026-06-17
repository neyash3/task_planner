from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, validates

Base = declarative_base()

class Task(Base):
  __tablename__ = "tasks"

  id = Column(Integer, primary_key=True)
  task_name = Column(String(50), nullable=False)
  description = Column(Text, default = '')
  status = Column(String(20), default='To do')

  @validates('task_name')
  def validate_name(self,key,name):
    if not isinstance(name, str):
      raise TypeError("Task name must be a string")
    if not name:
      raise ValueError("Task name can't be empty")
    return name

  @validates('description')
  def validate_description(self,key,description):
    if not isinstance(description, str):
      raise TypeError("Description must be a string")
    return description

  @validates('status')
  def validate_status(self, key, status):
    if not status in ['To do','In progress','Finished']:
      raise ValueError("Invalid status")
    return status
