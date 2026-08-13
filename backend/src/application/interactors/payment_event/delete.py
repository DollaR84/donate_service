import uuid

from application import interfaces


class BaseDeletePaymentEvent:

    def __init__(self, gateway: interfaces.DeletePaymentEventInterface):
        self.gateway = gateway


class DeletePaymentEventById(BaseDeletePaymentEvent):

    async def __call__(self, event_id: int) -> None:
        await self.gateway.delete_by_id(event_id)


class DeletePaymentEventByOrderId(BaseDeletePaymentEvent):

    async def __call__(self, order_id: uuid.UUID) -> None:
        await self.gateway.delete_by_order_id(order_id)
