from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from app.routes import auth_routes, todo_routes
from app.db import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router, prefix="/api/auth")
app.include_router(todo_routes.router, prefix="/api")

app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
def root():
	return RedirectResponse(url="/static/login.html")


@app.get("/login")
def login_page():
	return RedirectResponse(url="/static/login.html")


@app.get("/register")
def register_page():
	return RedirectResponse(url="/static/register.html")


@app.get("/todo")
def todo_page():
	return RedirectResponse(url="/static/todo.html")


@app.get("/todo.html")
def todo_html_page():
	return RedirectResponse(url="/static/todo.html")