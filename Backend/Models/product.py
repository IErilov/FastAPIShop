from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class ProductModel(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(index=True)
    price: Mapped[float] = mapped_column()
    tax: Mapped[float] = mapped_column(default=0.0)
