from abc import abstractmethod
from typing import Protocol
import uuid


class DeleteDonationInterface(Protocol):

    @abstractmethod
    async def delete_by_order_id(self, order_id: uuid.UUID) -> None:
        ...
