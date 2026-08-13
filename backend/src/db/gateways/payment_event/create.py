from sqlalchemy import insert, select

from db.domain import NewPaymentEventModel
from db.models import PaymentEvent

from ..base import BaseGateway


class CreatePaymentEventGateway(BaseGateway[int, PaymentEvent]):

    async def create(self, data: NewPaymentEventModel) -> int:
        order_id_clause = (
            PaymentEvent.order_id.is_(None)
            if data.order_id is None
            else PaymentEvent.order_id == data.order_id
        )

        select_stmt = (
            select(PaymentEvent)
            .where(
                order_id_clause,
                PaymentEvent.signature == data.signature,
                PaymentEvent.data == data.data,
            )
        )

        existing_event = await self._get(
            stmt=select_stmt,
            error_message="Failed to check existing payment event",
            is_multiple=False,
        )

        if existing_event is not None:
            return existing_event.id

        insert_stmt = (
            insert(PaymentEvent)
            .values(
                order_id=data.order_id,
                data=data.data,
                signature=data.signature,
                is_valid=data.is_valid,
                processing_result=data.processing_result,
            )
            .returning(PaymentEvent.id)
        )

        return await self._create(
            stmt=insert_stmt,
            error_message="Failed to create payment event",
        )
