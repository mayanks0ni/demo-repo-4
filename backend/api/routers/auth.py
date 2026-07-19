from fastapi import APIRouter, Depends, HTTPException
from core.security import create_access_token

router = APIRouter()

@router.post("/login")
def login(username: str):
    if username == "admin":
        token = create_access_token({"sub": username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=400, detail="Incorrect username")
