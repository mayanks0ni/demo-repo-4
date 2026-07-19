from fastapi import FastAPI
from api.routers import tasks, auth
from models.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TaskVault API", version="1.0.0")

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the vulnerable TaskVault API"}
