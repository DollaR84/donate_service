import uuid

from sqlalchemy import update

from application.types import DonationStatus
from db.models import Donation

from ..base import BaseGateway


class UpdateDonationGateway(BaseGateway[uuid.UUID, Donation]):

    async def update_status(self, order_id: uuid.UUID, status: DonationStatus) -> uuid.UUID:
        stmt = (
            update(Donation)
            .where(Donation.order_id == order_id)
            .values(status=status)
            .returning(Donation.order_id)
        )
        return await self._update(
            stmt=stmt,
            error_message=f"Failed to update donation status for order_id={order_id}",
        )
