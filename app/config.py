from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    secret_key: str = "secret"
    algorithm: str = "HS256"

    class Config:
        env_file = ".env"

    # model_config = SettingsConfigDict(env_file = ".env")

settings = Settings()
