from pydantic_settings import BaseSettings , SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",
                extra="ignore"
            )
        
    database_url: str = (
            "postgresql+asyncpg://auth:auth@auth-postgres:5432/auth"
        )

    jwt_secret_key: SecretStr 
    jwt_algoritm: str = "HS256"
    
settings = Settings()