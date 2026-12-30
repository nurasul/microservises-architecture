from fastapi import APIRouter , Depends

from app.config import settings
from app.api_client_httpx import request_service
from app.schemas import Token , UserLogin , UserRegister 
from app.auth import CurrentUser , get_current_user

router = APIRouter(prefix="/auth")


@router.post("/register" , response_model= Token)
async def register(payload : UserRegister):
    return await request_service(method="POST",
                           url=f"{settings.AUTH_SERVICE_URL}/register",
                           json_body=payload.model_dump(mode="json"))

@router.post("/login" , response_model= Token)
async def login(payload : UserLogin):
    return await  request_service(method="POST",
                           url=f"{settings.AUTH_SERVICE_URL}/login",
                           json_body=payload.model_dump(mode="json"))

@router.get("/me" , response_model=CurrentUser)
def get_me(current_user = Depends(get_current_user)):
    return current_user