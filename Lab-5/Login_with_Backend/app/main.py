import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.db import Base, engine
from app.routes import auth_routes
app = FastAPI()
app.include_router(auth_routes.router, prefix="/api")

Base.metadata.create_all(bind=engine)

BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")

app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")