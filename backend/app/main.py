from fastapi import FastAPI

from backend.app.database.connection import engine, Base
from backend.app.models.todo import Todo
from backend.app.routes.todo import router as todo_router


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Todo Management API",
    description="A REST API for managing daily tasks",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Welcome to Todo Management API!",
        "status": "Running Successfully",
        "version": "1.0.0"
    }


# Register Todo Routes
app.include_router(todo_router)