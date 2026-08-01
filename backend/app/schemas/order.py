from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.order import DeliveryType, OrderStatus, PaymentMethod, PaymentStatus


class OrderItemCreate(BaseModel):
    product_id: str
    quantity: float = Field(gt=0)


class OrderCreate(BaseModel):
    vendor_id: str
    items: list[OrderItemCreate] = Field(min_length=1)
    delivery_type: DeliveryType = DeliveryType.PICKUP
    delivery_address: str | None = None
    payment_method: PaymentMethod = PaymentMethod.CASH


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    product_id: str
    quantity: float
    unit_price: float
    subtotal: float


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    buyer_id: str
    vendor_id: str
    status: OrderStatus
    delivery_type: DeliveryType
    delivery_address: str | None
    total_amount: float
    payment_method: PaymentMethod
    payment_status: PaymentStatus
    source_channel: str
    created_at: datetime
    items: list[OrderItemOut]


class OrderStatusUpdate(BaseModel):
    status: OrderStatus
