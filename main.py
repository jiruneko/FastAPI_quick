from fastapi import FastAPI
from routers import users

app = FastAPI()
app.include_router(users.router)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI!!"}