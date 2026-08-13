from sqlalchemy import update

from db.models import PaymentEvent

from ..base import BaseGateway


class UpdatePaymentEventGateway(BaseGateway[int, PaymentEvent]):

    async def update_processing_result(
        self,
        event_id: int,
        is_valid: bool,
        processing_result: str,
    ) -> int:
        stmt = (
            update(PaymentEvent)
            .where(PaymentEvent.id == event_id)
            .values(
                is_valid=is_valid,
                processing_result=processing_result,
            )
            .returning(PaymentEvent.id)
        )

        return await self._update(
            stmt=stmt,
            error_message=f"Failed to update payment event with id={event_id}",
        )
