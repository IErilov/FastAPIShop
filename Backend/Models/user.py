from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class UserModel(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    UserName: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(100), index=True)
    password: Mapped[str] = mapped_column(String(255)) 
    role: Mapped[str] = mapped_column(String(20), default="user", server_default="user")