from typing import Optional
import uuid

from application import dto
from application import interfaces


class BaseGetPaymentEvent:

    def __init__(self, gateway: interfaces.GetPaymentEventInterface):
        self.gateway = gateway


class GetPaymentEventById(BaseGetPaymentEvent):

    async def __call__(self, event_id: int) -> Optional[dto.PaymentEventData]:
        domain_data = await self.gateway.get_by_id(event_id)
        return dto.PaymentEventData(**domain_data.dict()) if domain_data else None


class GetPaymentEventsByOrderId(BaseGetPaymentEvent):

    async def __call__(self, order_id: uuid.UUID) -> list[dto.PaymentEventData]:
        domain_data = await self.gateway.get_by_order_id(order_id)
        return [
            dto.PaymentEventData(**item.dict())
            for item in domain_data
        ]


class GetUnlinkPaymentEvents(BaseGetPaymentEvent):

    async def __call__(self) -> list[dto.PaymentEventData]:
        domain_data = await self.gateway.get_unlinked_events()
        return [
            dto.PaymentEventData(**item.dict())
            for item in domain_data
        ]
