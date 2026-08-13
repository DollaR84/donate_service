import uuid

from sqlalchemy import insert

from db.domain import NewDonationModel
from db.models import Donation

from ..base import BaseGateway


class CreateDonationGateway(BaseGateway[uuid.UUID, Donation]):

    async def create(self, data: NewDonationModel) -> uuid.UUID:
        insert_stmt = (
            insert(Donation)
            .values(
                donor_name=data.donor_name,
                amount=data.amount,
                currency=data.currency,
                status=data.status,
            )
            .returning(Donation.order_id)
        )

        return await self._create(
            stmt=insert_stmt,
            error_message="Failed to create donation",
        )
