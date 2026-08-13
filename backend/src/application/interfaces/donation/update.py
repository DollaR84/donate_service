from abc import abstractmethod
from typing import Protocol
import uuid

from application.types import DonationStatus


class UpdateDonationInterface(Protocol):

    @abstractmethod
    async def update_status(self, order_id: uuid.UUID, status: DonationStatus) -> uuid.UUID:
        ...
