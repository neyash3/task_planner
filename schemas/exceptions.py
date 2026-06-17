import json

class NotFoundError(Exception):
  def __init__(self, message, error_code):
    self.message = message
    self.error_code = error_code

  def as_dict(self):
    return {
      "error": "NotFoundError",
      "error_code": self.error_code,
      "msg": self.message
    }

  def __str__(self):
    return f"{self.message} (Error_code: {self.error_code})"

class TaskValidationError(Exception):
  def __init__(self, message, error_code):
    self.message = message
    self.error_code = error_code

  def as_dict(self):
    return {
      "error": "TaskValidationError",
      "error_code": self.error_code,
      "msg": self.message
    }

  def __str__(self):
    return f"{self.message} (Error_code: {self.error_code})"