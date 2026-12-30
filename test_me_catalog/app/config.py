from pydantic_settings import SettingsConfigDict, BaseSettings


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    database_url : str = (
        "postgresql+psycopg2://test_me_catalog:test_me_catalog@127.0.0.1:5432/test_me_catalog"
        )

settings = Settings()
    