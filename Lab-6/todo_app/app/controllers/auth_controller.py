from app.db import SessionLocal
from app.models import User
from app.core.security import hash_password, verify_password, create_token
from fastapi import HTTPException, status

def register(username, password):
    db = SessionLocal()
    try:
        clean_username = username.strip()
        if not clean_username or not password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username and password are required",
            )

        existing = db.query(User).filter(User.username == clean_username).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username already exists",
            )

        user = User(username=clean_username, password=hash_password(password))
        db.add(user)
        db.commit()

        return {"msg": "Registered"}
    finally:
        db.close()

def login(username, password):
    db = SessionLocal()
    try:
        clean_username = username.strip()
        user = db.query(User).filter(User.username == clean_username).first()

        if not user or not verify_password(password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password",
            )

        token = create_token({"user_id": user.id})
        return {"access_token": token}
    finally:
        db.close()