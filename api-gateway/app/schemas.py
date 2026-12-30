from pydantic import BaseModel, EmailStr , Field , ConfigDict
from datetime import datetime

class CredentialsBase(BaseModel):
    email: EmailStr
    password: str = Field( min_length=8, max_length=128)

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field( min_length=8)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserRead(BaseModel):

    model_config = {
        "from_attributes": True
    }

    id: str
    email: EmailStr
    password_hash: str
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user : UserRead


class CatalogCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name : str 
    price : int 
    tovar_count : int

class CatalogRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : str
    name : str 
    price : int 
    tovar_count : int




class OrderCreateSchema(BaseModel):
    name : str
    items : list['OrderItemCreateSchema']


class OrderItemCreateSchema(BaseModel):

    product_id : str
    quantity : int

class OrderReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : str
    name : str
    total_amount : int
    status : str
    items : list['OrderItemReadSchema']

class OrderItemReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : str
    order_id : str
    product_id : str
    price : int 
    quantity : int