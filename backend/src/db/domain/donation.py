from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
import uuid

from application.types import DonationStatus, CurrencyType

from .base import BaseModel


@dataclass(slots=True, kw_only=True)
class BaseDonationModel(BaseModel):
    donor_name: str
    amount: Decimal
    currency: CurrencyType = CurrencyType.UAH
    status: DonationStatus = DonationStatus.PENDING


@dataclass(slots=True, kw_only=True)
class NewDonationModel(BaseDonationModel):
    pass


@dataclass(slots=True)
class DonationModel(BaseDonationModel):
    id: int
    order_id: uuid.UUID
    created_at: datetime
