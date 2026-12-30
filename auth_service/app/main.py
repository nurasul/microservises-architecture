from fastapi import FastAPI , Depends , status , HTTPException
from sqlalchemy.ext.asyncio import AsyncSession 
from sqlalchemy import select
from contextlib import asynccontextmanager

from app.schemas import UserRegister,UserRead , Token , UserLogin
from app.database import get_db , engine
from app.models import User , Base
from app.security import verify_password , hash_password, create_access_token


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)


@app.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(payload: UserRegister , db : AsyncSession = Depends(get_db) ):
    existing_user = await db.scalar(
        select(User).where(User.email == payload.email)
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This email is already registered"
        )

    user = User(email = payload.email , 
                password_hash =  hash_password(payload.password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    access_token =  create_access_token(user)
    return Token(access_token=access_token , user= UserRead.model_validate(user))


@app.post("/login" , response_model= Token)
async def login(payload : UserLogin , db : AsyncSession = Depends(get_db)): 
    user = await db.scalar(select(User).where(User.email == payload.email))

    if not user or not verify_password(payload.password , user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED )
    
    access_token = create_access_token(user)
    return Token(access_token = access_token, user=UserRead.model_validate(user))