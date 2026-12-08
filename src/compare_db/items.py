from collections.abc import Iterable
from dataclasses import dataclass
from itertools import batched, chain, groupby

from sqlalchemy import select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from compare_db.models import (
    CatalogProduct,
    CatalogProductDetails,
    CatalogProductDwg,
    ErpItem,
)

_CATALOG_BATCH_SIZE = 1000


@dataclass(frozen=True, slots=True)
class ErpItemData:
    id: int
    article: str
    name: str
    is_visible: int
    status: int | None
    is_deleted: int


def load_erp_items(engine: Engine) -> list[ErpItemData]:
    """Fetch only the six comparison fields from the ERP items table."""
    statement = select(
        ErpItem.id,
        ErpItem.article,
        ErpItem.name,
        ErpItem.is_visible,
        ErpItem.status,
        ErpItem.is_deleted,
    )
    with Session(engine) as session:
        return [ErpItemData(*row) for row in session.execute(statement)]


@dataclass(frozen=True, slots=True)
class CatalogProductData:
    id: int
    article: str | None
    name: str | None
    status: int | None
    is_visible: int
    is_deleted: int | None
    balance: int | None
    top_view: int | None
    image: int | None
    dwg: tuple[int, ...]


def load_catalog_products(
    engine: Engine, product_ids: Iterable[int]
) -> list[CatalogProductData]:
    """Fetch matching products in input order, once per distinct ID.

    The catalog has no product deletion flag. Media values are file IDs;
    drawings are returned in drawing ID order without filtering by deletion status.
    """
    ids = tuple(dict.fromkeys(product_ids))
    if not ids:
        return []

    statement = (
        select(
            CatalogProduct.id,
            CatalogProduct.article,
            CatalogProduct.name,
            CatalogProduct.status,
            CatalogProduct.is_visible,
            CatalogProduct.balance,
            CatalogProductDetails.top_id,
            CatalogProductDetails.image_id,
            CatalogProductDwg.file_id,
        )
        .outerjoin(CatalogProduct.details)
        .outerjoin(CatalogProduct.drawings)
        .order_by(CatalogProduct.id, CatalogProductDwg.id)
    )
    products: dict[int, CatalogProductData] = {}
    with Session(engine) as session:
        for batch in batched(ids, _CATALOG_BATCH_SIZE):
            rows = session.execute(statement.where(CatalogProduct.id.in_(batch)))
            for product_id, group in groupby(rows, key=lambda row: row.id):
                first = next(group)
                products[product_id] = CatalogProductData(
                    id=product_id,
                    article=first.article,
                    name=first.name,
                    status=first.status,
                    is_visible=first.is_visible,
                    is_deleted=None,
                    balance=first.balance,
                    top_view=first.top_id,
                    image=first.image_id,
                    dwg=tuple(
                        row.file_id
                        for row in chain((first,), group)
                        if row.file_id is not None
                    ),
                )
    return [products[product_id] for product_id in ids if product_id in products]
