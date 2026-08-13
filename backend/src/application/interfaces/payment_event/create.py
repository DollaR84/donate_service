from abc import abstractmethod
from typing import Protocol

from db.domain import NewPaymentEventModel


class CreatePaymentEventInterface(Protocol):

    @abstractmethod
    async def create(self, data: NewPaymentEventModel) -> int:
        ...
