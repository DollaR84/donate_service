from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
import uuid

from application.types import DonationStatus, CurrencyType

from .base import BaseData


@dataclass(slots=True, kw_only=True)
class BaseDonationData(BaseData):
    amount: Decimal
    currency: CurrencyType = CurrencyType.UAH

    donor_name: str
    status: DonationStatus = DonationStatus.PENDING


@dataclass(slots=True, kw_only=True)
class NewDonationData(BaseDonationData):
    pass


@dataclass(slots=True)
class DonationData(BaseDonationData):
    id: int
    order_id: uuid.UUID
    created_at: datetime
