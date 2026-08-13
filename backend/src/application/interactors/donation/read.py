from typing import Optional
import uuid

from application import dto
from application import interfaces
from application.types import DonationStatus


class BaseGetDonation:

    def __init__(self, gateway: interfaces.GetDonationInterface):
        self.gateway = gateway


class GetDonationById(BaseGetDonation):

    async def __call__(self, donation_id: int) -> Optional[dto.DonationData]:
        domain_data = await self.gateway.get_by_id(donation_id)
        return dto.DonationData(**domain_data.dict()) if domain_data else None


class GetDonationByOrderId(BaseGetDonation):

    async def __call__(self, order_id: uuid.UUID) -> Optional[dto.DonationData]:
        domain_data = await self.gateway.get_by_order_id(order_id)
        return dto.DonationData(**domain_data.dict()) if domain_data else None


class GetDonations(BaseGetDonation):

    async def __call__(self, limit: int = 100, offset: int = 0) -> list[dto.DonationData]:
        domain_data = await self.gateway.get_all(limit=limit, offset=offset)
        return [
            dto.DonationData(**item.dict())
            for item in domain_data
        ]


class GetDonationsByStatus(BaseGetDonation):

    async def __call__(self, status: DonationStatus) -> list[dto.DonationData]:
        domain_data = await self.gateway.get_by_status(status)

        return [
            dto.DonationData(**item.dict())
            for item in domain_data
        ]


class GetDonationExistsByOrderId(BaseGetDonation):

    async def __call__(self, order_id: uuid.UUID) -> bool:
        return await self.gateway.exists_by_order_id(order_id)
