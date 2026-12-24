
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict

Priority = Literal["Low", "Medium", "High"]

class TodoCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=300)
    completed: bool = False
    priority: Priority = "Medium"
    due_date: date | None = None

class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=300)
    completed: bool | None = None
    priority: Priority | None = None
    due_date: date | None = None

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    priority: Priority
    due_date: date | None

    model_config = ConfigDict(from_attributes=True)