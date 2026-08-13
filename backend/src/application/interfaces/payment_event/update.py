from abc import abstractmethod
from typing import Protocol


class UpdatePaymentEventInterface(Protocol):

    @abstractmethod
    async def update_processing_result(
        self,
        event_id: int,
        is_valid: bool,
        processing_result: str,
    ) -> int:
        ...
