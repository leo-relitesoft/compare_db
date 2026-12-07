from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from compare_db.models import ErpItem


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
