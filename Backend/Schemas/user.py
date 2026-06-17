from pydantic import BaseModel

class UserLogin(BaseModel):
    UserName: str
    password: str

class UserCreate(UserLogin):
    name: str

# 3. Схема ответа (Пароль из ответа лучше ИСКЛЮЧИТЬ в целях безопасности)
class UserResponse(BaseModel):
    id: int
    UserName: str
    name: str
    role: str       # Добавили роль для передачи во Vue

    class Config:
        from_attributes = True # Для SQLAlchemy 2.0 (бывший orm_mode)
