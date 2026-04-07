from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings and configuration."""
    
    # Database
    DATABASE_URL: str
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # App
    DEBUG: bool = False
    APP_NAME: str = "FastAPI App"
    APP_VERSION: str = "1.0.0"
    
    model_config = SettingsConfigDict(
        env_file = ".env.example",
        case_sensitive = True)


settings = Settings()
