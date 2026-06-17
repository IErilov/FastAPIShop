# /app/Service/Auth/login.py
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from Models.user import UserModel
from Schemas.user import UserLogin
from Utils.security import verify_password  # Убедитесь, что здесь чистый bcrypt

async def login(user_data: UserLogin, db: AsyncSession):
    # 1. Асинхронный поиск пользователя в базе данных
    stmt = select(UserModel).filter(UserModel.UserName == user_data.UserName)
    result = await db.execute(stmt)
    db_user = result.scalars().first()
    
    # 2. Проверка существования и пароля
    if not db_user or not verify_password(user_data.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Неверный логин или пароль"
        )
        
    # 3. Возврат чистых данных пользователя для Vue 3
    return {
        "status": "authorized", 
        "message": f"Привет, {db_user.name}!",
        "user": {
            "id": db_user.id,
            "UserName": db_user.UserName,
            "name": db_user.name,
            "role": db_user.role
        }
    }
# /app/Service/Auth/login.py
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from Models.user import UserModel
from Schemas.user import UserLogin
from Utils.security import verify_password

async def login(user_data: UserLogin, db: AsyncSession):
    stmt = select(UserModel).filter(UserModel.UserName == user_data.UserName)
    result = await db.execute(stmt)
    db_user = result.scalars().first()
    if not db_user or not verify_password(user_data.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Неверный логин или пароль"
        )
        
    return {
        "status": "authorized", 
        "message": f"Привет, {db_user.name}!",
        "user": {
            "id": db_user.id,
            "UserName": db_user.UserName,
            "name": db_user.name,
            "role": db_user.role
        }
    }