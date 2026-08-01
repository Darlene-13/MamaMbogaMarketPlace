import enum
import uuid
from datetime import datetime

from sqlalchemy import DateTime, Enum, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class GroupOrderStatus(str, enum.Enum):
    OPEN = "open"           # accepting participants
    FULFILLED = "fulfilled"  # target hit, vendor notified
    CLOSED = "closed"       # deadline passed, target not hit
    CANCELLED = "cancelled"


class GroupOrder(Base):
    """A pooled bulk-buy: a vendor (or the platform) offers a discounted
    per-unit price on a product IF enough buyers in the same neighbourhood
    commit to a combined target quantity before a deadline. This is the
    'community bulk buying' differentiator, e.g. 20 households in Kawangware
    jointly buy a 50kg sack of onions at wholesale price instead of each
    paying retail for a handful."""

    __tablename__ = "group_orders"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    vendor_id: Mapped[str] = mapped_column(String(36), ForeignKey("vendors.id"), nullable=False)
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)

    target_quantity: Mapped[float] = mapped_column(Float, nullable=False)
    current_quantity: Mapped[float] = mapped_column(Float, default=0.0)
    min_quantity_per_person: Mapped[float] = mapped_column(Float, default=1.0)

    # discounted bulk price, lower than the product's normal price_per_unit
    bulk_price_per_unit: Mapped[float] = mapped_column(Float, nullable=False)

    deadline: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[GroupOrderStatus] = mapped_column(Enum(GroupOrderStatus), default=GroupOrderStatus.OPEN)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    participants: Mapped[list["GroupOrderParticipant"]] = relationship(
        back_populates="group_order", cascade="all, delete-orphan"
    )


class GroupOrderParticipant(Base):
    __tablename__ = "group_order_participants"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    group_order_id: Mapped[str] = mapped_column(String(36), ForeignKey("group_orders.id"), nullable=False)
    buyer_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False)

    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    joined_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    group_order: Mapped["GroupOrder"] = relationship(back_populates="participants")
