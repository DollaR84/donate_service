from datetime import datetime
from decimal import Decimal
import uuid

from pydantic import BaseModel, Field

from application.types import CurrencyType, DonationStatus


class DonationCreate(BaseModel):
    donor_name: str = Field(min_length=1, max_length=255)
    amount: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    currency: CurrencyType = CurrencyType.UAH


class DonationResponse(BaseModel):
    id: int
    order_id: uuid.UUID
    donor_name: str
    amount: Decimal
    currency: CurrencyType
    status: DonationStatus
    created_at: datetime


class WebhookPayload(BaseModel):
    data: str
    signature: str


class WebhookResponse(BaseModel):
    status: str
    message: str
