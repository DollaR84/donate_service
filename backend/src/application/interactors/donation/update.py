import uuid

from application import interfaces
from application.types import DonationStatus


class UpdateDonationStatus:

    def __init__(self, gateway: interfaces.UpdateDonationInterface):
        self.gateway = gateway

    async def __call__(self, order_id: uuid.UUID, status: DonationStatus) -> uuid.UUID:
        return await self.gateway.update_status(order_id, status)
