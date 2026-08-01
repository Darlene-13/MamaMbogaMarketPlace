from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class VendorCreate(BaseModel):
    business_name: str = Field(min_length=2, max_length=120)
    description: str | None = None
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    address_text: str | None = None


class VendorUpdate(BaseModel):
    business_name: str | None = None
    description: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    address_text: str | None = None
    is_open: bool | None = None


class VendorOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    user_id: str
    business_name: str
    description: str | None
    latitude: float
    longitude: float
    address_text: str | None
    is_open: bool
    is_verified: bool
    rating_avg: float
    rating_count: int
    created_at: datetime


class VendorNearbyOut(VendorOut):
    distance_km: float
