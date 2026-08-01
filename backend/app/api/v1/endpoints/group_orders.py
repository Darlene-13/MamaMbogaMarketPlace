from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.deps import get_current_user, require_vendor
from app.core.database import get_db
from app.models.group_order import GroupOrder, GroupOrderParticipant, GroupOrderStatus
from app.models.user import User
from app.models.vendor import Vendor
from app.schemas.group_order import GroupOrderCreate, GroupOrderJoin, GroupOrderOut

router = APIRouter(prefix="/group-orders", tags=["group-orders"])


@router.post("", response_model=GroupOrderOut, status_code=status.HTTP_201_CREATED)
async def create_group_order(
    payload: GroupOrderCreate,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    vendor_result = await db.execute(select(Vendor).where(Vendor.user_id == current_user.id))
    vendor = vendor_result.scalars().first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Create a vendor profile first")

    group_order = GroupOrder(vendor_id=vendor.id, **payload.model_dump())
    db.add(group_order)
    await db.commit()
    await db.refresh(group_order)
    return group_order


@router.get("", response_model=list[GroupOrderOut])
async def list_group_orders(
    status_filter: GroupOrderStatus | None = Query(default=GroupOrderStatus.OPEN, alias="status"),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(GroupOrder).options(selectinload(GroupOrder.participants))
    if status_filter:
        stmt = stmt.where(GroupOrder.status == status_filter)
    result = await db.execute(stmt.order_by(GroupOrder.deadline.asc()))
    return result.scalars().all()


@router.get("/{group_order_id}", response_model=GroupOrderOut)
async def get_group_order(group_order_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(GroupOrder)
        .options(selectinload(GroupOrder.participants))
        .where(GroupOrder.id == group_order_id)
    )
    group_order = result.scalars().first()
    if not group_order:
        raise HTTPException(status_code=404, detail="Group order not found")
    return group_order


@router.post("/{group_order_id}/join", response_model=GroupOrderOut)
async def join_group_order(
    group_order_id: str,
    payload: GroupOrderJoin,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(GroupOrder)
        .options(selectinload(GroupOrder.participants))
        .where(GroupOrder.id == group_order_id)
    )
    group_order = result.scalars().first()
    if not group_order:
        raise HTTPException(status_code=404, detail="Group order not found")
    if group_order.status != GroupOrderStatus.OPEN:
        raise HTTPException(status_code=400, detail="This bulk buy is no longer open")
    if group_order.deadline < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Deadline has passed")
    if payload.quantity < group_order.min_quantity_per_person:
        raise HTTPException(
            status_code=400,
            detail=f"Minimum contribution is {group_order.min_quantity_per_person}",
        )
    remaining = group_order.target_quantity - group_order.current_quantity
    if payload.quantity > remaining:
        raise HTTPException(status_code=400, detail=f"Only {remaining} left to fill this bulk buy")

    db.add(
        GroupOrderParticipant(
            group_order_id=group_order.id, buyer_id=current_user.id, quantity=payload.quantity
        )
    )
    group_order.current_quantity += payload.quantity
    if group_order.current_quantity >= group_order.target_quantity:
        group_order.status = GroupOrderStatus.FULFILLED

    await db.commit()

    result = await db.execute(
        select(GroupOrder)
        .options(selectinload(GroupOrder.participants))
        .where(GroupOrder.id == group_order_id)
    )
    return result.scalars().first()
