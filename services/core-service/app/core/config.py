from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Core Service"
    API_V1_STR: str = "/api/v1"

    DATABASE_URL: str = "postgresql+asyncpg://core_user:core_pass@db-core/core_db"
    AUTH_SERVICE_URL: str = "http://auth-service:8000"

    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:80",
        "http://localhost",
    ]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
