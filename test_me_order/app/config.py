from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",
            extra="ignore"
        )
    
    database_url : str = (
            "postgresql+psycopg2://test_me_order:test_me_order@127.0.0.1:5432/test_me_order"
            )
    test_catalog_service_url : str = "http://test_me_catalog-test_me_catalog-service-1:8001"
    http_timeout_seconds : int = 7 

    rabbitmq_url : str = "amqp://admin:admin123@rabbitmq_service:5672/"
    payment_success_routing_key : str = "payment.success"
    payment_exchange_name : str = "payment.events"
    payment_queue_name : str = "payment.results"
    
settings = Settings()