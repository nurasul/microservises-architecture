from fastapi.security import HTTPAuthorizationCredentials , HTTPBearer 
from pydantic import BaseModel , EmailStr , ValidationError
import jwt
from fastapi import HTTPException , status , Depends

from app.config import settings


class CurrentUser(BaseModel):
    id : str
    email : EmailStr


def decode_access_token(token: str) -> CurrentUser:
    try:
        payload = jwt.decode(
            jwt=token,
            key=settings.jwt_secret_key.get_secret_value(),
            algorithms=[settings.jwt_algoritm]
        )
        return CurrentUser(id= payload["user_id"], email= payload["email"])
    except (jwt.PyJWTError , ValidationError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)


def get_current_user(
        cridentials : HTTPAuthorizationCredentials | None = Depends(HTTPBearer())
        ) -> CurrentUser: 
    if cridentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return decode_access_token(cridentials.credentials)