from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import require_vendor
from app.core.database import get_db
from app.models.product import Product
from app.models.user import User
from app.models.vendor import Vendor
from app.schemas.product import ProductCreate, ProductOut, ProductUpdate

router = APIRouter(tags=["products"])


async def _get_owned_vendor(db: AsyncSession, user: User) -> Vendor:
    result = await db.execute(select(Vendor).where(Vendor.user_id == user.id))
    vendor = result.scalars().first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Create a vendor profile first")
    return vendor


@router.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def create_product(
    payload: ProductCreate,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    vendor = await _get_owned_vendor(db, current_user)
    product = Product(vendor_id=vendor.id, **payload.model_dump())
    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product


@router.get("/vendors/{vendor_id}/products", response_model=list[ProductOut])
async def list_vendor_products(vendor_id: str, active_only: bool = True, db: AsyncSession = Depends(get_db)):
    stmt = select(Product).where(Product.vendor_id == vendor_id)
    if active_only:
        stmt = stmt.where(Product.is_active == True)  # noqa: E712
    result = await db.execute(stmt)
    return result.scalars().all()


@router.patch("/products/{product_id}", response_model=ProductOut)
async def update_product(
    product_id: str,
    payload: ProductUpdate,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    vendor = await _get_owned_vendor(db, current_user)
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.vendor_id != vendor.id:
        raise HTTPException(status_code=403, detail="Not your product")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(product, field, value)

    await db.commit()
    await db.refresh(product)
    return product


@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: str,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    vendor = await _get_owned_vendor(db, current_user)
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.vendor_id != vendor.id:
        raise HTTPException(status_code=403, detail="Not your product")

    await db.delete(product)
    await db.commit()
