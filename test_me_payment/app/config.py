from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",
            extra="ignore"
        )
    
    database_url: str = (
    "postgresql+asyncpg://test_me_payment:test_me_payment@payment-postgres:5432/test_me_payment"
    )
    rabbitmq_url : str = (
            "amqp://admin:admin123@rabbitmq_service:5672/"
        )
    payment_success_routing_key : str = "payment.success"
    payment_exchange_name : str = "payment.events"

settings = Settings()