from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Role

router = APIRouter(
    prefix="/roles",
)

@router.get("")
def get_roles(db: Session = Depends(get_db)):
    return db.query(Role).all()

@router.get("/{role_id}")
def get_roles(role_id: int, db: Session = Depends(get_db)):
    return db.query(Role).get(role_id)
