import uuid

from application import dto
from application import interfaces

from db import domain


class CreateDonation:

    def __init__(self, gateway: interfaces.CreateDonationInterface):
        self.gateway = gateway

    async def __call__(self, data: dto.NewDonationData) -> uuid.UUID:
        domain_data = domain.NewDonationModel(**data.dict())
        return await self.gateway.create(domain_data)
