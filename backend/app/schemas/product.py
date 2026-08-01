from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.product import ProductCategory, ProductUnit


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    category: ProductCategory
    unit: ProductUnit
    price_per_unit: float = Field(gt=0)
    quantity_available: float = Field(ge=0, default=0)
    image_url: str | None = None


class ProductUpdate(BaseModel):
    name: str | None = None
    category: ProductCategory | None = None
    unit: ProductUnit | None = None
    price_per_unit: float | None = Field(default=None, gt=0)
    quantity_available: float | None = Field(default=None, ge=0)
    image_url: str | None = None
    is_active: bool | None = None


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    vendor_id: str
    name: str
    category: ProductCategory
    unit: ProductUnit
    price_per_unit: float
    quantity_available: float
    image_url: str | None
    is_active: bool
    created_at: datetime
