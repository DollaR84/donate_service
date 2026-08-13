from dataclasses import dataclass
from datetime import datetime
import uuid

from .base import BaseData


@dataclass(slots=True, kw_only=True)
class BasePaymentEventData(BaseData):
    order_id: uuid.UUID | None
    data: str
    signature: str

    is_valid: bool = False
    processing_result: str


@dataclass(slots=True, kw_only=True)
class NewPaymentEventData(BasePaymentEventData):
    pass


@dataclass(slots=True)
class PaymentEventData(BasePaymentEventData):
    id: int
    created_at: datetime
