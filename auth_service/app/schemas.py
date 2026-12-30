from pydantic import BaseModel, EmailStr , Field
from datetime import datetime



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