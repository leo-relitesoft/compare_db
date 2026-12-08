import unittest
from unittest.mock import patch

from sqlalchemy import create_engine, event

from compare_db.items import CatalogProductData, load_catalog_products


class LoadCatalogProductsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = create_engine("sqlite://")
        self.addCleanup(self.engine.dispose)
        with self.engine.begin() as conn:
            conn.exec_driver_sql(
                "CREATE TABLE product (id INTEGER PRIMARY KEY, article TEXT, name TEXT, "
                "status INTEGER, is_visible INTEGER NOT NULL, balance INTEGER)"
            )
            conn.exec_driver_sql(
                "CREATE TABLE product_details (id INTEGER PRIMARY KEY, "
                "top_id INTEGER, image_id INTEGER)"
            )
            conn.exec_driver_sql(
                "CREATE TABLE product_dwg (id INTEGER PRIMARY KEY, "
                "product_id INTEGER, file_id INTEGER, deleted INTEGER)"
            )
            conn.exec_driver_sql(
                "INSERT INTO product VALUES (?, ?, ?, ?, ?, ?)",
                [
                    (1, "A1", "First", 2, 1, 0),
                    (2, None, None, None, 0, None),
                    (3, "A3", "Unrequested", 0, 1, 5),
                ],
            )
            conn.exec_driver_sql("INSERT INTO product_details VALUES (1, 101, 102)")
            conn.exec_driver_sql(
                "INSERT INTO product_dwg VALUES (?, ?, ?, ?)",
                [(4, 1, 204, 1), (3, 1, 203, 0), (2, 1, None, None), (1, 3, 201, 0)],
            )

    def test_loads_matching_products_and_media_once_per_id(self) -> None:
        with patch("compare_db.items._CATALOG_BATCH_SIZE", 2):
            products = load_catalog_products(self.engine, iter([2, 999, 1, 2]))

        self.assertEqual(
            products,
            [
                CatalogProductData(2, None, None, None, 0, None, None, None, None, ()),
                CatalogProductData(1, "A1", "First", 2, 1, None, 0, 101, 102, (203, 204)),
            ],
        )

    def test_empty_ids_do_not_connect(self) -> None:
        @event.listens_for(self.engine, "checkout")
        def unexpected_checkout(*args: object) -> None:
            self.fail("An empty ID list should not open a database connection")

        self.assertEqual(load_catalog_products(self.engine, []), [])


if __name__ == "__main__":
    unittest.main()
