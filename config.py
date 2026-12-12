from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    DATABASE_URL: str = "local_password"  # fallback
    APP_NAME: str = "LMS Backend"
    APP_VERSION: str ="0.1.0"
    APP_ENV: str ="development"
    DEBUG:bool=True

    API_PREFIX: str = "/api/v1"

    HOST:str = "127.0.0.1"
    PORT:int = 8000

    DATABASE_URL: str="sqlite:///./lms.db"

model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",  
        extra="ignore",
        case_sensitive=True
    )

@lru_cache # it will not create a new object when the get_setting() function will called multiple times

def get_setting() -> Settings:
    return Settings()

settings = get_setting()  # type: ignore