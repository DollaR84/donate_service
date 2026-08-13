from application import interfaces


class UpdatePaymentEventProcessingResult:

    def __init__(self, gateway: interfaces.UpdatePaymentEventInterface):
        self.gateway = gateway

    async def __call__(self, event_id: int, is_valid: bool, processing_result: str) -> int:
        return await self.gateway.update_processing_result(event_id, is_valid, processing_result)
