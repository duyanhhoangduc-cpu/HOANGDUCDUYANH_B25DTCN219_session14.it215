from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.product import ProductCreate, ProductResponse
from app.services.product import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return get_all_products(db)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = get_product_by_id(product_id, db)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product


@router.post("/", response_model=ProductResponse,
             status_code=status.HTTP_201_CREATED)
def add_product(product: ProductCreate,
                db: Session = Depends(get_db)):
    return create_product(product, db)


@router.put("/{product_id}", response_model=ProductResponse)
def edit_product(
        product_id: int,
        product: ProductCreate,
        db: Session = Depends(get_db)
):

    updated = update_product(product_id, product, db)

    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return updated


@router.delete("/{product_id}")
def remove_product(
        product_id: int,
        db: Session = Depends(get_db)
):

    deleted = delete_product(product_id, db)

    if deleted is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return {
        "message": "Delete successfully"
    }