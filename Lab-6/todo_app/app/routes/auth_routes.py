from fastapi import APIRouter
from pydantic import BaseModel
from app.controllers import auth_controller

router = APIRouter()


class AuthRequest(BaseModel):
    username: str
    password: str

@router.post("/register")
def register(payload: AuthRequest):
    return auth_controller.register(payload.username, payload.password)

@router.post("/login")
def login(payload: AuthRequest):
    return auth_controller.login(payload.username, payload.password)