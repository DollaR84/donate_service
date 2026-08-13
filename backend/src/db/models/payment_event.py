from typing import Optional, TYPE_CHECKING
import uuid

import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.dialects.postgresql import UUID as PgUUID

from ..base import Base
from ..mixins import TimeCreateMixin


if TYPE_CHECKING:
    from .donation import Donation


class PaymentEvent(TimeCreateMixin, Base):

    order_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        PgUUID(as_uuid=True),
        sa.ForeignKey("donations.order_id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    data: so.Mapped[str] = so.mapped_column(sa.Text, nullable=False)
    signature: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=False)

    is_valid: so.Mapped[bool] = so.mapped_column(sa.Boolean, nullable=False, default=False)
    processing_result: so.Mapped[str] = so.mapped_column(sa.Text, nullable=False)

    donation: so.Mapped[Optional["Donation"]] = so.relationship(
        back_populates="events",
        lazy="selectin",
    )
