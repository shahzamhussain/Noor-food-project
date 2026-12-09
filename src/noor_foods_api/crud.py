from sqlmodel import Session, col, or_, select

from .models import Category, Product, ProductCreate, ProductUpdate


def list_categories(session: Session) -> list[Category]:
    statement = select(Category).order_by(col(Category.category_id))
    return list(session.exec(statement).all())


def list_products(
    session: Session,
    *,
    category_id: int | None = None,
    search: str | None = None,
    in_stock: bool | None = None,
    limit: int = 20,
    offset: int = 0,
) -> list[Product]:
    statement = select(Product)
    if category_id is not None:
        statement = statement.where(Product.category_id == category_id)
    if search:
        search_pattern = f"%{search}%"
        statement = statement.where(
            or_(
                col(Product.name).ilike(search_pattern),
                col(Product.sku).ilike(search_pattern),
            )
        )
    if in_stock is True:
        statement = statement.where(Product.stock_quantity > 0)
    elif in_stock is False:
        statement = statement.where(Product.stock_quantity == 0)
    statement = (
        statement.order_by(col(Product.product_id))
        .offset(offset)
        .limit(limit)
    )
    return list(session.exec(statement).all())


def create_product(session: Session, payload: ProductCreate) -> Product:
    product = Product.model_validate(payload)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def update_product(
    session: Session,
    product: Product,
    payload: ProductUpdate,
) -> Product:
    changes = payload.model_dump(exclude_unset=True)
    if any(value is None for value in changes.values()):
        raise ValueError("Product fields cannot be set to null.")
    Product.model_validate({**product.model_dump(), **changes})
    product.sqlmodel_update(changes)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def delete_product(session: Session, product: Product) -> None:
    session.delete(product)
    session.commit()
