from fastapi import APIRouter
from pydantic import BaseModel
from app.controllers import todo_controller

router = APIRouter()


class TodoCreateRequest(BaseModel):
    title: str
    user_id: int

@router.post("/todo")
def create(payload: TodoCreateRequest):
    return todo_controller.create_todo(payload.title, payload.user_id)

@router.get("/todo/{user_id}")
def read(user_id: int):
    return todo_controller.get_todos(user_id)