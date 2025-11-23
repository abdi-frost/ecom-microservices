from sqlalchemy.orm import Session
from app.db.deps import get_db
from app.db.repository import user as user_repository
from app.schemas.user import UserCreate, UserUpdate, UserRead
from app.schemas.response import ActionResponse, ListResponse, ErrorResponse, DataResponse
from fastapi import HTTPException, status

class UserService:
    @staticmethod
    def get_user_by_email(db_session: Session, email: str) -> DataResponse[UserRead]:
        user = user_repository.get_user_by_email(db_session, email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with email {email} not found"
            )
        return DataResponse[UserRead](data=UserRead.model_validate(user))
    
    @staticmethod
    def get_user_by_id(db_session: Session, id) -> DataResponse[UserRead]:
        user = user_repository.get_user_by_id(db_session, id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {id} not found"
            )
        return DataResponse[UserRead](data=UserRead.model_validate(user))
    
    @staticmethod
    def get_all_users(db_session: Session, limit: int, skip: int) -> ListResponse[UserRead]:
        try:
            users, total = user_repository.get_users(db_session, limit=limit, skip=skip)
            return ListResponse[UserRead](
                data=[UserRead.model_validate(user) for user in users],
                total=total,
                limit=limit,
                page=skip // limit + 1
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
    
    @staticmethod
    def create_new_user(db_session: Session, user_create: UserCreate) -> DataResponse[UserRead]:
        existing_user = user_repository.get_user_by_email(db_session, user_create.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"User with email {user_create.email} already exists"
            )
        try:
            user = user_repository.create_user(db_session, user_create)
            return DataResponse[UserRead](
                data=UserRead.model_validate(user),
                message="User created successfully"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
            
    @staticmethod
    def update_user(db_session: Session, user_id: str, user_update: UserUpdate) -> DataResponse[UserRead]:
        user = user_repository.get_user_by_id(db_session, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        try:
            updated_user = user_repository.update_user(db_session, user_id, user_update)
            return DataResponse[UserRead](
                data=UserRead.model_validate(updated_user),
                message="User updated successfully"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )
            
    @staticmethod
    def delete_user(db_session: Session, user_id: str) -> ActionResponse:
        user = user_repository.get_user_by_id(db_session, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        try:
            user_repository.delete_user(db_session, user)
            return ActionResponse(
                message="User deleted successfully"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=str(e)
            )