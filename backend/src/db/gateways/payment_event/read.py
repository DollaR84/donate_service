import uuid

from sqlalchemy import select

from db.domain import PaymentEventModel
from db.models import PaymentEvent

from ..base import BaseGateway


class GetPaymentEventGateway(BaseGateway[int, PaymentEvent]):

    async def get_by_id(self, event_id: int) -> PaymentEventModel | None:
        stmt = select(PaymentEvent).where(PaymentEvent.id == event_id)
        result = await self._get(
            stmt=stmt,
            error_message=f"Failed to fetch payment event by id={event_id}",
            is_multiple=False,
        )

        return PaymentEventModel(**result.to_dict()) if result else None

    async def get_by_order_id(self, order_id: uuid.UUID) -> list[PaymentEventModel]:
        stmt = (
            select(PaymentEvent)
            .where(PaymentEvent.order_id == order_id)
            .order_by(PaymentEvent.created_at.asc())
        )
        results = await self._get(
            stmt=stmt,
            error_message=f"Failed to fetch payment events for order_id={order_id}",
            is_multiple=True,
        )

        return [
            PaymentEventModel(**result.to_dict())
            for result in results
        ]

    async def get_unlinked_events(self) -> list[PaymentEventModel]:
        stmt = (
            select(PaymentEvent)
            .where(PaymentEvent.order_id.is_(None))
            .order_by(PaymentEvent.created_at.desc())
        )
        results = await self._get(
            stmt=stmt,
            error_message="Failed to fetch unlinked payment events",
            is_multiple=True,
        )

        return [
            PaymentEventModel(**result.to_dict())
            for result in results
        ]
