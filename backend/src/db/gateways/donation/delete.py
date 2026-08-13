import uuid

from sqlalchemy import delete

from db.models import Donation

from ..base import BaseGateway


class DeleteDonationGateway(BaseGateway[uuid.UUID, Donation]):

    async def delete_by_order_id(self, order_id: uuid.UUID) -> None:
        stmt = delete(Donation).where(Donation.order_id == order_id)
        await self._delete(
            stmt=stmt,
            error_message=f"Failed to delete donation by order_id={order_id}",
        )
