from concurrent.futures import ThreadPoolExecutor

from sqlalchemy import text
from sqlalchemy.engine import Engine

from compare_db.db import get_engines


def _ping(engine: Engine) -> str:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return engine.url.render_as_string(hide_password=True)


def main() -> None:
    engines = get_engines()
    with ThreadPoolExecutor(max_workers=len(engines)) as pool:
        targets = list(pool.map(_ping, engines))
    for target in targets:
        print(f"Connected to {target}")


if __name__ == "__main__":
    main()
