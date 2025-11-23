from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from sqlalchemy.exc import SQLAlchemyError
from app.schemas import user

def get_user_by_id(db: Session, id: str) -> User | None:
    try:
        return db.query(User).filter(User.id == id).first()
    except SQLAlchemyError as error:
        raise RuntimeError(f"Error getting user by id {id}: {error}")

def get_user_by_email(db: Session, email: str) -> User | None:
    try:
        return db.query(User).filter(User.email == email).first()
    except SQLAlchemyError as error:
        raise RuntimeError(f"Error getting user by email {email}: {error}")

# retrun list of users with paginations and total users count
def get_users(db: Session, skip: int = 0, limit: int = 100) -> tuple[list[User], int]:
    try:
        users = db.query(User).offset(skip).limit(limit).all()
        total = db.query(User).count()
        return users, total
    except SQLAlchemyError as error:
        raise RuntimeError(f"Error getting users: {error}")

def create_user(db: Session, user_create: UserCreate) -> User:
    try:
        new_user = User(
            email=user_create.email,
            hashed_password=user_create.password,
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except SQLAlchemyError as error:
        db.rollback()
        raise RuntimeError(f"Error creating user: {error}")

def update_user(db: Session, user_id: str, user_update: UserUpdate) -> User | None:
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        for field, value in user_update.model_dump(exclude_unset=True).items():
            setattr(user, field, value)
        db.commit()
        db.refresh(user)
        return user
    except SQLAlchemyError as error:
        db.rollback()
        raise RuntimeError(f"Error updating user: {error}")

def delete_user(db: Session, user: User) -> None:
    try:
        db.delete(user)
        db.commit()
    except SQLAlchemyError as error:
        db.rollback()
        raise RuntimeError(f"Error deleting user: {error}")