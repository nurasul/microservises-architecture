from pwdlib import PasswordHash
import jwt
from datetime import datetime , timedelta
from app.config import settings



password_hash = PasswordHash.recommended()


def hash_password(password:str):
    return password_hash.hash(password)


def verify_password(password : str , encoded_password):
    return password_hash.verify(password , encoded_password)


def create_access_token(user):
    now = datetime.now()
    expires_in = now + timedelta(seconds=3600)
    payload = {
        "user_id" : user.id,
        "email" : user.email,
        "role" : "user",
        "exp" : expires_in
    }
    token = jwt.encode(payload,
                       key=settings.jwt_secret_key.get_secret_value(),
                       algorithm=settings.jwt_algoritm)
    return token