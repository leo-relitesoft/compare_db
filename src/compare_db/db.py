import os
from functools import lru_cache

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


def _engine_from_env(name: str) -> Engine:
    load_dotenv()
    url = os.environ.get(name)
    if not url:
        raise RuntimeError(f"{name} is not set. Add it to the environment or a .env file.")
    return create_engine(url, pool_pre_ping=True)


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    return _engine_from_env("DB_ERP_URL")


@lru_cache(maxsize=1)
def get_engine_2() -> Engine:
    return _engine_from_env("DB_FRONT_URL")


def get_engines() -> tuple[Engine, Engine]:
    return get_engine(), get_engine_2()
