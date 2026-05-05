# pip install fastapi / pip install uvicorn / pip install pydantic
# lancer serveur : uvicorn main:app --reload
# url documentation automatique : http://127.0.0.1:8000/docs

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import Request

from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Process-Time"] = "42"
    return response

@app.exception_handler(404)
async def custom_404_handler(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={"message": "Désolé, la ressource demandée est introuvable."}
    )

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur mon API FastAPI !"}   

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Salut, {name}!"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"message": f"L'utilisateur avec l'ID {user_id} a été récupéré"}
