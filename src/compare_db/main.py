from concurrent.futures import ThreadPoolExecutor

from sqlalchemy import text
from sqlalchemy.engine import Engine

from compare_db.db import get_engines
from compare_db.items import load_catalog_products, load_erp_items


def _ping(engine: Engine) -> str:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return engine.url.render_as_string(hide_password=True)


def main() -> None:
    erp_engine, front_engine = get_engines()
    with ThreadPoolExecutor(max_workers=2) as pool:
        erp_task = pool.submit(load_erp_items, erp_engine)
        front_task = pool.submit(_ping, front_engine)
        erp_items = erp_task.result()
        front_target = front_task.result()

    catalog_products = load_catalog_products(
        front_engine, (item.id for item in erp_items)
    )

    print(f"Connected to {erp_engine.url.render_as_string(hide_password=True)}")
    print(f"Connected to {front_target}")
    print(f"Loaded {len(erp_items)} ERP items")
    print(f"Loaded {len(catalog_products)} matching catalog products")


if __name__ == "__main__":
    main()
