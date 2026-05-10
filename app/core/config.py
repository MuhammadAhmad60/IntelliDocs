import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class settings(BaseSettings):
    APP_NAME: str = "IntelliDocs"
    DEBUG: bool = True
    APP_VERSION: str = "0.1.0"
    SECRET_KEY:str = "default_secret_key"

    model_config = SettingsConfigDict(env_file=".env")

settings = settings()