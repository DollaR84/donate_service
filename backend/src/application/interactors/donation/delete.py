import uuid

from application import interfaces


class DeleteDonationByOrderId:

    def __init__(self, gateway: interfaces.DeleteDonationInterface):
        self.gateway = gateway

    async def __call__(self, order_id: uuid.UUID) -> None:
        await self.gateway.delete_by_order_id(order_id)
