from contextlib import asynccontextmanager
from fastapi import APIRouter, FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import Session
from Schemas.user import UserCreate, UserLogin
from Service.Auth.register import register_user
from database import get_db, engine, Base
from Models.product import ProductModel
from Schemas.product import ProductCreate
from Service.Auth.login import login as auth_login
from fastapi.exceptions import RequestValidationError
from fastapi import Request
from fastapi.responses import JSONResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

# Настройка CORS
origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print("!!! Ошибка валидации Pydantic:", exc.errors())
    print("!!! Присланное тело запроса:", await request.body())
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors(), "body": str(await request.body())},
    )


@app.post("/products/")
async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_db)):
    calculated_tax = product.price * 0.2 if product.price > 0 else 0.0
    
    db_product = ProductModel(
        name=product.name,
        price=product.price,
        tax=calculated_tax
    )
    
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    
    return {
        "message": "Товар успешно добавлен", 
        "data": {
            "id": db_product.id,
            "name": db_product.name,
            "price": db_product.price,
            "tax": db_product.tax
        }
    }

@app.get("/products/")
async def get_all_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ProductModel).order_by(ProductModel.id))
    products = result.scalars().all()
    
    return [
        {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "tax": product.tax
        }
        for product in products
    ]

@app.post("/user/register/", status_code=201)
async def register_endpoint(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    return await register_user(user_data, db) 

@app.post("/user/login/")
async def login_endpoint(user_data: UserLogin, db: AsyncSession = Depends(get_db)):
    return await auth_login(user_data, db)