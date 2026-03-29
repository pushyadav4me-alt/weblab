from app.db import SessionLocal
from app.models import User

def register_user(username, password):
    db = SessionLocal()

    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        db.close()
        return {"message": "Username already exists"}

    user = User(username=username, password=password)
    db.add(user)
    db.commit()
    db.close()

    return {"message": "User registered"}


def get_all_users():
    db = SessionLocal()

    users = db.query(User).all()
    db.close()

    return users