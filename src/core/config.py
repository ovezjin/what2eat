from typing import Literal

from anyio.functools import lru_cache
from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "what to eat"
    debug: bool = False

    db_type: Literal["postgres", "sqlite"] = "sqlite"

    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_name: str = "what2eat"

    pool_size: int = 20
    max_overflow: int = 10
    pool_timeout: int = 30
    # pool_pre_ping: bool = True

    pool_recycle: int = 3600
    pool_use_lifo: bool = False
    echo: bool = True

    sqlite_db_path: str = "./data/what2eat.db"

    @computed_field
    @property
    def database_url(self) -> str:
        if self.db_type == "sqlite":
            return f"sqlite:///{self.sqlite_db_path}"
        elif self.db_type == "postgres":
            return (f"postgresql+asyncpg://{self.db_user}:{self.database_password}"
                    f"@{self.db_host}:{self.db_port}/{self.db_user}")
        else:
            raise ValueError(f"Unknown database type: {self.db_type}")

    @computed_field
    @property
    def engine_options(self) -> dict:
        if self.db_type == "postgres":
            return {
                "pool_size": self.pool_size,
                "max_overflow": self.max_overflow,
                "pool_timeout": self.pool_timeout,
                # "pool_pre_ping": self.pool_pre_ping,
                "pool_recycle": self.pool_recycle,
                "pool_use_lifo": self.pool_use_lifo,
                "echo": self.echo,
            }
        return {"echo": self.echo}

    jwt_secret_key = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


@lru_cache()
def get_settings() -> Settings:
    return Settings()
settings = get_settings()
