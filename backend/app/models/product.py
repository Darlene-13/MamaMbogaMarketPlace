import enum
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Enum, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ProductCategory(str, enum.Enum):
    VEGETABLES = "vegetables"
    FRUITS = "fruits"
    TUBERS = "tubers"
    GRAINS_CEREALS = "grains_cereals"
    HERBS_SPICES = "herbs_spices"
    OTHER = "other"


class ProductUnit(str, enum.Enum):
    KG = "kg"
    BUNCH = "bunch"
    PIECE = "piece"
    LITRE = "litre"
    TIN = "tin"  # common local measure (e.g. "tin ya maharagwe")


class Product(Base):
    __tablename__ = "products"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    vendor_id: Mapped[str] = mapped_column(String(36), ForeignKey("vendors.id"), nullable=False)

    name: Mapped[str] = mapped_column(String(120), nullable=False)
    category: Mapped[ProductCategory] = mapped_column(Enum(ProductCategory), nullable=False)
    unit: Mapped[ProductUnit] = mapped_column(Enum(ProductUnit), nullable=False)

    price_per_unit: Mapped[float] = mapped_column(Float, nullable=False)
    quantity_available: Mapped[float] = mapped_column(Float, default=0.0)

    image_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    vendor: Mapped["Vendor"] = relationship(back_populates="products")
