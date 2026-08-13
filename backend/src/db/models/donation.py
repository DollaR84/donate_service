from decimal import Decimal
from typing import TYPE_CHECKING
import uuid

import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.dialects.postgresql import UUID as PgUUID

from application.types import DonationStatus, CurrencyType

from ..base import Base
from ..mixins import TimeCreateMixin


if TYPE_CHECKING:
    from .payment_event import PaymentEvent


class Donation(TimeCreateMixin, Base):

    order_id: so.Mapped[uuid.UUID] = so.mapped_column(
        PgUUID(as_uuid=True),
        unique=True,
        nullable=False,
        default=uuid.uuid4,
    )

    amount: so.Mapped[Decimal] = so.mapped_column(sa.Numeric(10, 2), nullable=False)
    currency: so.Mapped[CurrencyType] = so.mapped_column(
        sa.Enum(CurrencyType, name="currency_type", create_constraint=True, validate_strings=True),
        default=CurrencyType.UAH,
        nullable=False,
    )

    donor_name: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=False)
    status: so.Mapped[DonationStatus] = so.mapped_column(
        sa.Enum(DonationStatus, name="donation_status", create_constraint=True, validate_strings=True),
        default=DonationStatus.PENDING,
        nullable=False,
        index=True,
    )

    events: so.Mapped[list["PaymentEvent"]] = so.relationship(
        back_populates="donation",
        cascade="all, delete-orphan",
    )
