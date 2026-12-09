from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlmodel import Session

from .database import get_session
from .models import Product

SessionDep = Annotated[Session, Depends(get_session)]


def get_product(product_id: int, session: SessionDep) -> Product:
    product = session.get(Product, product_id)
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return product


ProductDep = Annotated[Product, Depends(get_product)]
