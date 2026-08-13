from abc import abstractmethod
from typing import Protocol
import uuid

from application.types import DonationStatus
from db.domain import DonationModel


class GetDonationInterface(Protocol):

    @abstractmethod
    async def get_by_id(self, donation_id: int) -> DonationModel | None:
        ...

    @abstractmethod
    async def get_by_order_id(self, order_id: uuid.UUID) -> DonationModel | None:
        ...

    @abstractmethod
    async def get_all(self, limit: int = 100, offset: int = 0) -> list[DonationModel]:
        ...

    @abstractmethod
    async def get_by_status(self, status: DonationStatus) -> list[DonationModel]:
        ...

    @abstractmethod
    async def exists_by_order_id(self, order_id: uuid.UUID) -> bool:
        ...
