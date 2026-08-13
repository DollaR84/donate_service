import uuid

from sqlalchemy import delete

from db.models import PaymentEvent

from ..base import BaseGateway


class DeletePaymentEventGateway(BaseGateway[int, PaymentEvent]):

    async def delete_by_id(self, event_id: int) -> None:
        stmt = delete(PaymentEvent).where(PaymentEvent.id == event_id)
        await self._delete(
            stmt=stmt,
            error_message=f"Failed to delete payment event by id={event_id}",
        )

    async def delete_by_order_id(self, order_id: uuid.UUID) -> None:
        stmt = delete(PaymentEvent).where(PaymentEvent.order_id == order_id)
        await self._delete(
            stmt=stmt,
            error_message=f"Failed to delete payment events for order_id={order_id}",
        )
