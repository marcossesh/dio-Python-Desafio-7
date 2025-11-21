from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    database_name: str

    class Config:
        env_file = ".env"


settings = Settings(database_url="mongodb://localhost:27017", database_name="store_db")
