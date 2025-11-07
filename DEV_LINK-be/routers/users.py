from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import models,schemas
router=APIRouter(prefix="/users",tags=["Users"])
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post("/",response_model=schemas.User)
def create_user(User:schemas.UserCreate,db:Session=Depends(get_db)):
    new_user=models.User(username=User.username,email=User.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
@router.get("/",response_model=list[schemas.User])
def get_users(db:Session=Depends(get_db)):
    return db.query(models.User).all()
