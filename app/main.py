from fastapi import FastAPI
from .routers import posts, users, auth


app = FastAPI()

app.include_router(posts.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(auth.router)
app.include_router(posts.router)