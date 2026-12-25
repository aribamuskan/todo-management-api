from sqlalchemy.orm import Session

from backend.app.database.connection import SessionLocal, Base, engine
from backend.app.models.todo import Todo
from backend.app.schemas.todo import TodoCreate, TodoUpdate


# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)


# CREATE TODO
def create_todo(todo_data: TodoCreate):

    db: Session = SessionLocal()

    try:
        new_todo = Todo(**todo_data.model_dump())

        db.add(new_todo)
        db.commit()
        db.refresh(new_todo)

        return new_todo

    finally:
        db.close()


# GET ALL TODOS
def get_all_todos():

    db: Session = SessionLocal()

    try:
        return db.query(Todo).order_by(Todo.id.desc()).all()

    finally:
        db.close()


# GET SINGLE TODO
def get_todo(todo_id: int):

    db: Session = SessionLocal()

    try:
        return db.query(Todo).filter(
            Todo.id == todo_id
        ).first()

    finally:
        db.close()


# UPDATE TODO
def update_todo(todo_id: int, todo_data: TodoUpdate):

    db: Session = SessionLocal()

    try:
        todo = db.query(Todo).filter(
            Todo.id == todo_id
        ).first()

        if not todo:
            return None

        update_data = todo_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(todo, key, value)

        db.commit()
        db.refresh(todo)

        return todo

    finally:
        db.close()


# DELETE TODO
def delete_todo(todo_id: int):

    db: Session = SessionLocal()

    try:
        todo = db.query(Todo).filter(
            Todo.id == todo_id
        ).first()

        if not todo:
            return False

        db.delete(todo)
        db.commit()

        return True

    finally:
        db.close()


# MARK TODO AS COMPLETED
def complete_todo(todo_id: int):

    db: Session = SessionLocal()

    try:
        todo = db.query(Todo).filter(
            Todo.id == todo_id
        ).first()

        if not todo:
            return None

        todo.completed = True

        db.commit()
        db.refresh(todo)

        return todo

    finally:
        db.close()