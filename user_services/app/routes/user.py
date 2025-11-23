from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.schemas.user import UserCreate, UserUpdate, UserRead
from app.schemas.response import DataResponse, ListResponse, ActionResponse
from app.services.user_services import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model=ListResponse[UserRead])
def get_users(db: Session = Depends(get_db), limit: int = Query(100, ge=1), skip: int = Query(0, ge=0)):
    return UserService.get_all_users(db, limit, skip)

@router.get("/{user_id}", response_model=DataResponse[UserRead])
def get_user(user_id: str, db: Session = Depends(get_db)):
    return UserService.get_user_by_id(db, user_id)

@router.get("/email/{email}", response_model=DataResponse[UserRead])
def get_user_by_email(email: str, db: Session = Depends(get_db)):
    return UserService.get_user_by_email(db, email)

@router.post("/", response_model=DataResponse[UserRead])
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserService.create_new_user(db, user)

@router.put("/{user_id}", response_model=DataResponse[UserRead])
def update_user(user_id: str, user: UserUpdate, db: Session = Depends(get_db)):
    return UserService.update_user(db, user_id, user)

@router.delete("/{user_id}", response_model=ActionResponse)
def delete_user(user_id: str, db: Session = Depends(get_db)):
    return UserService.delete_user(db, user_id)