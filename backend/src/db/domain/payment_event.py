from dataclasses import dataclass
from datetime import datetime
import uuid

from .base import BaseModel


@dataclass(slots=True, kw_only=True)
class BasePaymentEventModel(BaseModel):
    order_id: uuid.UUID | None
    data: str
    signature: str

    processing_result: str
    is_valid: bool = False


@dataclass(slots=True, kw_only=True)
class NewPaymentEventModel(BasePaymentEventModel):
    pass


@dataclass(slots=True)
class PaymentEventModel(BasePaymentEventModel):
    id: int
    created_at: datetime
