
from sqlalchemy import Column, Integer, String, Boolean, Date
from backend.app.database.connection import Base

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(300), nullable=True)
    completed = Column(Boolean, default=False)
    priority = Column(String(20), default="Medium", nullable=False)
    due_date = Column(Date, nullable=True)