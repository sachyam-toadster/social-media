from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, users, posts
from . import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Social Media API running"}

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)
