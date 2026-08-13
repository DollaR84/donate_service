from abc import abstractmethod
from typing import Protocol
import uuid

from db.domain import NewDonationModel


class CreateDonationInterface(Protocol):

    @abstractmethod
    async def create(self, data: NewDonationModel) -> uuid.UUID:
        ...
