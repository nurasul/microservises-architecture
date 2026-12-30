from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, SecretStr

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",extra="ignore")

    cors_origins: list[str] = ["*"]
    jwt_secret_key : SecretStr
    jwt_algoritm : str = "HS256"

    TEST_CATALOG_SERVICE_URL: str = "http://test_me_catalog-service:8001"
    TEST_ORDER_SERVICE_URL: str = "http://test_me_order-service:8002"
    AUTH_SERVICE_URL: str = "http://auth-service:8004"

settings = Settings()
