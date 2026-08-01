from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, require_vendor
from app.core.config import settings
from app.core.database import get_db
from app.models.user import User
from app.models.vendor import Vendor
from app.schemas.vendor import VendorCreate, VendorNearbyOut, VendorOut, VendorUpdate
from app.services.geo import bounding_box, haversine_km

router = APIRouter(prefix="/vendors", tags=["vendors"])


@router.post("", response_model=VendorOut, status_code=status.HTTP_201_CREATED)
async def create_vendor_profile(
    payload: VendorCreate,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    existing = await db.execute(select(Vendor).where(Vendor.user_id == current_user.id))
    if existing.scalars().first():
        raise HTTPException(status_code=400, detail="Vendor profile already exists for this user")

    vendor = Vendor(user_id=current_user.id, **payload.model_dump())
    db.add(vendor)
    await db.commit()
    await db.refresh(vendor)
    return vendor


@router.get("/nearby", response_model=list[VendorNearbyOut])
async def nearby_vendors(
    lat: float = Query(..., ge=-90, le=90),
    lng: float = Query(..., ge=-180, le=180),
    radius_km: float = Query(default=settings.DEFAULT_SEARCH_RADIUS_KM, gt=0, le=50),
    only_open: bool = Query(default=True),
    db: AsyncSession = Depends(get_db),
):
    """Hyperlocal discovery: find vendors within radius_km of a buyer's
    location, sorted nearest-first."""
    min_lat, max_lat, min_lng, max_lng = bounding_box(lat, lng, radius_km)

    stmt = select(Vendor).where(
        Vendor.latitude.between(min_lat, max_lat),
        Vendor.longitude.between(min_lng, max_lng),
    )
    if only_open:
        stmt = stmt.where(Vendor.is_open == True)  # noqa: E712

    result = await db.execute(stmt)
    candidates = result.scalars().all()

    nearby = []
    for v in candidates:
        distance = haversine_km(lat, lng, v.latitude, v.longitude)
        if distance <= radius_km:
            data = VendorOut.model_validate(v).model_dump()
            data["distance_km"] = round(distance, 2)
            nearby.append(VendorNearbyOut(**data))

    nearby.sort(key=lambda x: x.distance_km)
    return nearby


@router.get("/{vendor_id}", response_model=VendorOut)
async def get_vendor(vendor_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Vendor).where(Vendor.id == vendor_id))
    vendor = result.scalars().first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    return vendor


@router.patch("/{vendor_id}", response_model=VendorOut)
async def update_vendor(
    vendor_id: str,
    payload: VendorUpdate,
    current_user: User = Depends(require_vendor),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(Vendor).where(Vendor.id == vendor_id))
    vendor = result.scalars().first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    if vendor.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your vendor profile")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(vendor, field, value)

    await db.commit()
    await db.refresh(vendor)
    return vendor
