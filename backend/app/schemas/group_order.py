from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.group_order import GroupOrderStatus


class GroupOrderCreate(BaseModel):
    product_id: str
    target_quantity: float = Field(gt=0)
    min_quantity_per_person: float = Field(gt=0, default=1)
    bulk_price_per_unit: float = Field(gt=0)
    deadline: datetime


class GroupOrderJoin(BaseModel):
    quantity: float = Field(gt=0)


class GroupOrderParticipantOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    buyer_id: str
    quantity: float
    joined_at: datetime


class GroupOrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    vendor_id: str
    product_id: str
    target_quantity: float
    current_quantity: float
    min_quantity_per_person: float
    bulk_price_per_unit: float
    deadline: datetime
    status: GroupOrderStatus
    created_at: datetime
    participants: list[GroupOrderParticipantOut] = []

    @property
    def progress_pct(self) -> float:
        return round(min(self.current_quantity / self.target_quantity, 1.0) * 100, 1) if self.target_quantity else 0
