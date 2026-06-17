from Models.user import UserModel
from Schemas.user import UserCreate
from database import get_db
from Utils.security import hash_password
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from fastapi import HTTPException, status
from sqlalchemy import select  # ИСПРАВЛЕНО: нужен select
from sqlalchemy.ext.asyncio import AsyncSession  # Для типизации сессии

from Models.user import UserModel
from Schemas.user import UserCreate
from Utils.security import hash_password


async def register_user(user_data: UserCreate, db: AsyncSession):
    stmt = select(UserModel).filter(UserModel.UserName == user_data.UserName)
    result = await db.execute(stmt)
    db_user = result.scalars().first()

    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Этот логин уже занят"
        )
    
    # Хешируем чистый пароль
    hashed_pwd = hash_password(user_data.password)
    
    # Определяем роль
    user_role = "user"
    
    # Создаем объект модели
    new_user = UserModel(
        UserName=user_data.UserName,
        name=user_data.name,
        password=hashed_pwd,
        role=user_role
    )
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    return {
        "status": "success",
        "message": "Пользователь успешно создан",
        "user": {
            "id": new_user.id,
            "UserName": new_user.UserName,
            "name": new_user.name,
            "role": new_user.role
        }
    }
