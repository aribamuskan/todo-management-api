from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models.todo import Todo
from backend.app.schemas.todo import (
    TodoCreate,
    TodoUpdate,
    TodoResponse
)

router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)


# CREATE TODO
@router.post("/", response_model=TodoResponse, status_code=201)
def create_todo(
    todo: TodoCreate,
    db: Session = Depends(get_db)
):

    new_todo = Todo(**todo.model_dump())

    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)

    return new_todo


# GET ALL TODOS
@router.get("/", response_model=list[TodoResponse])
def get_all_todos(db: Session = Depends(get_db)):

    todos = db.query(Todo).all()

    return todos


# GET SINGLE TODO
@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):

    todo = db.query(Todo).filter(
        Todo.id == todo_id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todo


# UPDATE TODO
@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    db: Session = Depends(get_db)
):

    todo = db.query(Todo).filter(
        Todo.id == todo_id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    update_data = todo_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="Provide at least one field to update"
        )

    for key, value in update_data.items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)

    return todo


# DELETE TODO
@router.delete("/{todo_id}")
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):

    todo = db.query(Todo).filter(
        Todo.id == todo_id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    db.delete(todo)
    db.commit()

    return {
        "message": "Todo deleted successfully"
    }


# MARK TODO AS COMPLETED
@router.patch("/{todo_id}/complete", response_model=TodoResponse)
def complete_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):

    todo = db.query(Todo).filter(
        Todo.id == todo_id
    ).first()

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    todo.completed = True

    db.commit()
    db.refresh(todo)

    return todo