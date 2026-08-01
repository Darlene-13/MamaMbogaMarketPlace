from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.deps import get_current_user, require_vendor
from app.core.database import get_db
from app.models.order import Order, OrderItem
from app.models.product import Product
from app.models.user import User
from app.models.vendor import Vendor
from app.schemas.order import OrderCreate, OrderOut, OrderStatusUpdate

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
async def create_order(
    payload: OrderCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    vendor_result = await db.execute(select(Vendor).where(Vendor.id == payload.vendor_id))
    vendor = vendor_result.scalars().first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")

    order = Order(
        buyer_id=current_user.id,
        vendor_id=payload.vendor_id,
        delivery_type=payload.delivery_type,
        delivery_address=payload.delivery_address,
        payment_method=payload.payment_method,
    )
    db.add(order)
    await db.flush()  # get order.id before adding items

    total = 0.0
    for item in payload.items:
        product_result = await db.execute(select(Product).where(Product.id == item.product_id))
        product = product_result.scalars().first()
        if not product or product.vendor_id != vendor.id:
            raise HTTPException(status_code=400, detail=f"Product {item.product_id} not available from this vendor")
        if product.quantity_available < item.quantity:
            raise HTTPException(status_code=400, detail=f"Not enough stock for {product.name}")

        subtotal = product.price_per_unit * item.quantity
        db.add(
            OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                unit_price=product.price_per_unit,
                subtotal=subtotal,
            )
        )
        product.quantity_available -= item.quantity
        total += subtotal

    order.total_amount = total
    await db.commit()

    result = await db.execute(
        select(Order).options(selectinload(Order.items)).where(Order.id == order.id)
    )
    return result.scalars().first()


@router.get("/me", response_model=list[OrderOut])
async def my_orders(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Order)
        .options(selectinload(Order.items))
        .where(Order.buyer_id == current_user.id)
        .order_by(Order.created_at.desc())
    )
    return result.scalars().all()


@router.get("/{order_id}", response_model=OrderOut)
async def get_order(
    order_id: str, current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Order).options(selectinload(Order.items)).where(Order.id == order_id)
    )
    order = result.scalars().first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    vendor_result = await db.execute(select(Vendor).where(Vendor.id == order.vendor_id))
    vendor = vendor_result.scalars().first()
    if order.buyer_id != current_user.id and (not vendor or vendor.user_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not your order")
    return order


@router.patch("/{order_id}/status", response_model=OrderOut)
async def update_order_status(
    order_id: str,
    payload: OrderStatusUpdate,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Order).options(selectinload(Order.items)).where(Order.id == order_id)
    )
    order = result.scalars().first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    vendor_result = await db.execute(select(Vendor).where(Vendor.id == order.vendor_id))
    vendor = vendor_result.scalars().first()
    if not vendor or vendor.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your order to update")

    order.status = payload.status
    await db.commit()
    await db.refresh(order)
    return order
