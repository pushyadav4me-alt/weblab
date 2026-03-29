from fastapi import APIRouter
from pydantic import BaseModel
from app.controllers import auth_controller

router = APIRouter()


class RegisterRequest(BaseModel):
    username: str
    password: str


@router.post("/register")
def register(payload: RegisterRequest):
    return auth_controller.register_user(payload.username, payload.password)


@router.get("/users")
def users():
    db_users = auth_controller.get_all_users()
    return [{"id": u.id, "username": u.username} for u in db_users]