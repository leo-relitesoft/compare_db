from __future__ import annotations

from decimal import Decimal

from sqlalchemy import Index
from sqlalchemy.dialects import mysql
from sqlalchemy.orm import DeclarativeBase, Mapped, foreign, mapped_column, relationship


class ErpBase(DeclarativeBase):
    type_annotation_map = {str: mysql.VARCHAR(255)}


class ErpItem(ErpBase):
    """Maps the existing ERP items table."""

    __tablename__ = "items"
    __table_args__ = (
        Index("article", "article"),
        Index("name", "name"),
        Index("id", "id"),
        {"mysql_engine": "InnoDB", "mysql_default_charset": "utf8mb3"},
    )

    id: Mapped[int] = mapped_column(mysql.INTEGER(unsigned=True), primary_key=True)
    guid: Mapped[str | None] = mapped_column(mysql.VARCHAR(36))
    is_visible: Mapped[int] = mapped_column(
        mysql.TINYINT(unsigned=True), server_default="0"
    )
    is_checked: Mapped[int | None] = mapped_column(mysql.SMALLINT, server_default="0")
    is_deleted: Mapped[int] = mapped_column(
        mysql.TINYINT(display_width=1), server_default="0"
    )
    del_date: Mapped[int] = mapped_column(server_default="0")
    author: Mapped[int] = mapped_column(mysql.INTEGER(unsigned=True))
    article: Mapped[str] = mapped_column(mysql.VARCHAR(64))
    category_id: Mapped[int] = mapped_column("categoryId", mysql.INTEGER(unsigned=True))
    name: Mapped[str]
    data_sheet: Mapped[int] = mapped_column("dataSheet", mysql.INTEGER(unsigned=True))
    weight: Mapped[float] = mapped_column(mysql.DOUBLE(unsigned=True, asdecimal=False))
    volume: Mapped[float] = mapped_column(mysql.DOUBLE(unsigned=True, asdecimal=False))
    appearance: Mapped[str] = mapped_column(mysql.VARCHAR(64))
    top_view: Mapped[int | None]
    size: Mapped[str] = mapped_column(mysql.VARCHAR(100))
    desc: Mapped[str | None] = mapped_column(mysql.TEXT)
    status: Mapped[int | None] = mapped_column(server_default="0")
    comments: Mapped[str | None] = mapped_column(mysql.TEXT)
    data_sheet_date: Mapped[str | None] = mapped_column(mysql.VARCHAR(20))
    url: Mapped[str | None]
    title: Mapped[str | None]
    meta_keys: Mapped[str | None] = mapped_column(mysql.TEXT)
    meta_desc: Mapped[str | None] = mapped_column(mysql.TEXT)
    hash: Mapped[str | None]
    updated_at: Mapped[int | None]
    task_met: Mapped[str | None]
    task_wood: Mapped[str | None]
    task_p_wood: Mapped[str | None]
    has_pwood: Mapped[int | None] = mapped_column(mysql.SMALLINT, server_default="1")
    has_wood: Mapped[int | None] = mapped_column(mysql.SMALLINT, server_default="1")
    has_metal: Mapped[int | None] = mapped_column(mysql.SMALLINT, server_default="1")
    is_checked_pwood: Mapped[int] = mapped_column(mysql.SMALLINT, server_default="0")
    is_checked_wood: Mapped[int] = mapped_column(mysql.SMALLINT, server_default="0")
    is_checked_metal: Mapped[int] = mapped_column(mysql.SMALLINT, server_default="0")
    is_checked_fasteners: Mapped[int] = mapped_column(mysql.SMALLINT, server_default="0")
    is_checked_work: Mapped[int] = mapped_column(mysql.SMALLINT, server_default="0")
    guid_spb: Mapped[str | None]
    guid_msk: Mapped[str | None]
    guid_spe: Mapped[str | None] = mapped_column(mysql.VARCHAR(36))
    guid_thn: Mapped[str | None] = mapped_column(mysql.VARCHAR(36))
    updated_at_price: Mapped[int] = mapped_column(server_default="0")
    gost: Mapped[str | None] = mapped_column(mysql.TEXT)
    modification: Mapped[str | None]
    inclusive_ready: Mapped[int | None]
    initiator_id: Mapped[int | None] = mapped_column(mysql.SMALLINT)
    clone_source_item_id: Mapped[int | None]
    archive_id: Mapped[int | None]
    guid_blg: Mapped[str | None] = mapped_column(mysql.VARCHAR(36))
    description_technical: Mapped[str | None] = mapped_column(mysql.TEXT)
    public_balance: Mapped[int] = mapped_column(mysql.SMALLINT, server_default="0")
    square: Mapped[Decimal | None] = mapped_column(mysql.DECIMAL(12, 2))
    comment_for_tech_docs: Mapped[str | None] = mapped_column(
        mysql.TEXT, comment="Комментарий к ТО/ТЗ"
    )
    technical_description_id: Mapped[int | None] = mapped_column(
        mysql.INTEGER(unsigned=True), comment="Идентификатор документа ТО"
    )
    technical_description_is_not_required: Mapped[int] = mapped_column(
        mysql.TINYINT, server_default="0", comment="Техническое описание не требуется"
    )
    technical_enquiry_id: Mapped[int | None] = mapped_column(
        mysql.INTEGER(unsigned=True), comment="Идентификатор документа ТЗ"
    )
    technical_enquiry_is_not_required: Mapped[int] = mapped_column(
        mysql.TINYINT, server_default="0", comment="Техническое задание не требуется"
    )
    article_for_nameplate: Mapped[str | None] = mapped_column(
        mysql.VARCHAR(64), comment="Артикул изделия для печати шильд"
    )
    no_nameplate: Mapped[int] = mapped_column(
        mysql.TINYINT,
        server_default="0",
        comment="Не формировать шильду: 0 — формировать, 1 — не формировать",
    )
    max_production_date: Mapped[int | None] = mapped_column(
        mysql.INTEGER(unsigned=True),
        comment=(
            "Макс. дата производства; если расчётная позже — подставляется граница "
            "(unix UTC, начало дня)"
        ),
    )


_CATALOG_CHARSET = "utf8mb3"
_CATALOG_COLLATION = "utf8mb3_unicode_ci"
_CATALOG_TABLE_OPTIONS = {
    "mysql_engine": "InnoDB",
    "mysql_default_charset": _CATALOG_CHARSET,
    "mysql_collate": _CATALOG_COLLATION,
}


class CatalogBase(DeclarativeBase):
    type_annotation_map = {
        str: mysql.VARCHAR(255, charset=_CATALOG_CHARSET, collation=_CATALOG_COLLATION),
    }


class CatalogProduct(CatalogBase):
    """Maps the existing front database product table."""

    __tablename__ = "product"
    __table_args__ = (Index("product-slug-idx", "slug"), _CATALOG_TABLE_OPTIONS)

    id: Mapped[int] = mapped_column(primary_key=True)
    article: Mapped[str | None]
    category_id: Mapped[int | None]
    is_visible: Mapped[int]
    status: Mapped[int | None]
    balance: Mapped[int | None]
    popularity: Mapped[int | None]
    inclusive: Mapped[int | None]
    slug: Mapped[str | None]
    name: Mapped[str | None]
    description: Mapped[str | None]
    age_id: Mapped[int | None]
    length: Mapped[int | None]
    width: Mapped[int | None]
    height: Mapped[int | None]
    area: Mapped[int | None]
    fall_height: Mapped[int | None]
    joint: Mapped[str | None]
    show3d: Mapped[int | None] = mapped_column(server_default="0")
    is_scientific: Mapped[int | None] = mapped_column(server_default="0")
    updated_at: Mapped[int | None]

    # The catalog links these IDs by convention, without a foreign key constraint.
    details: Mapped[CatalogProductDetails | None] = relationship(
        primaryjoin=lambda: CatalogProduct.id == foreign(CatalogProductDetails.id),
        back_populates="product",
        viewonly=True,
    )
    drawings: Mapped[list[CatalogProductDwg]] = relationship(
        primaryjoin=lambda: CatalogProduct.id == foreign(CatalogProductDwg.product_id),
        back_populates="product",
        viewonly=True,
    )


class CatalogProductDetails(CatalogBase):
    """Maps the existing front database product_details table."""

    __tablename__ = "product_details"
    __table_args__ = _CATALOG_TABLE_OPTIONS

    id: Mapped[int] = mapped_column(primary_key=True, comment="FK product.id")
    content: Mapped[str | None] = mapped_column(
        mysql.TEXT(charset=_CATALOG_CHARSET, collation=_CATALOG_COLLATION)
    )
    image_id: Mapped[int | None]
    top_id: Mapped[int | None]
    gallery_id: Mapped[int | None]

    product: Mapped[CatalogProduct | None] = relationship(
        primaryjoin=lambda: foreign(CatalogProductDetails.id) == CatalogProduct.id,
        back_populates="details",
        viewonly=True,
    )


class CatalogProductDwg(CatalogBase):
    """Maps the existing front database product_dwg table."""

    __tablename__ = "product_dwg"
    __table_args__ = {
        "mysql_engine": "InnoDB",
        "mysql_default_charset": "utf8mb4",
        "mysql_collate": "utf8mb4_unicode_ci",
    }

    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int]
    name: Mapped[str | None] = mapped_column(
        mysql.VARCHAR(255, charset="utf8mb4", collation="utf8mb4_unicode_ci")
    )
    file_id: Mapped[int | None]
    deleted: Mapped[int | None]

    product: Mapped[CatalogProduct | None] = relationship(
        primaryjoin=lambda: foreign(CatalogProductDwg.product_id) == CatalogProduct.id,
        back_populates="drawings",
        viewonly=True,
    )
