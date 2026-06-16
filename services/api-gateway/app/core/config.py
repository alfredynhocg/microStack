from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    auth_service_url: str = "http://auth-service:8000"
    core_service_url: str = "http://core-service:8000"
    compras_service_url: str = "http://compras-service:8000"
    allowed_origins: str = "http://localhost:5173,http://localhost:80,http://localhost"


settings = Settings()
