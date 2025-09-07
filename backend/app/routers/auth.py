from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models
from ..schemas import LoginIn, LoginOut

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=LoginOut)
def login(data: LoginIn, db: Session = Depends(get_db)):
    g = db.query(models.Guardian).filter(models.Guardian.phone == data.phone).first()
    if not g:
        raise HTTPException(status_code=404, detail="Phone not found; seed first")
    return LoginOut(guardian_id=g.id, name=g.name)
