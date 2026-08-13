from application import dto
from application import interfaces

from db import domain


class CreatePaymentEvent:

    def __init__(self, gateway: interfaces.CreatePaymentEventInterface):
        self.gateway = gateway

    async def __call__(self, data: dto.NewPaymentEventData) -> int:
        domain_data = domain.NewPaymentEventModel(**data.dict())
        return await self.gateway.create(domain_data)
