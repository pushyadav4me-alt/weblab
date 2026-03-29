from app.db import SessionLocal
from app.models import Todo, User
from fastapi import HTTPException, status

def create_todo(title, user_id):
    db = SessionLocal()
    try:
        clean_title = title.strip()
        if not clean_title:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Title is required",
            )

        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )

        todo = Todo(title=clean_title, user_id=user_id)
        db.add(todo)
        db.commit()

        return {"msg": "Todo added"}
    finally:
        db.close()

def get_todos(user_id):
    db = SessionLocal()
    try:
        todos = db.query(Todo).filter(Todo.user_id == user_id).all()
        return [{"id": todo.id, "title": todo.title, "user_id": todo.user_id} for todo in todos]
    finally:
        db.close()