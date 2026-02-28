# from pydantic_settings import BaseSettings


# class Settings(BaseSettings):
#     database_url: str
#     secret_key: str 
#     algorithm: str = "HS256"
#     access_token_expire_minutes: int = 30

#     class Config:
#         env_file = ".env"


# settings = Settings()


from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    postgres_user: str
    postgres_password: str
    database_url: str
    postgres_host: str
    postgres_port: int

    model_config = ConfigDict(
        env_file=".env",
        extra="ignore"  # ВАЖНО
    )


settings = Settings()
