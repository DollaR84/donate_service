import uuid

from sqlalchemy import select

from application.types import DonationStatus
from db.domain import DonationModel
from db.models import Donation

from ..base import BaseGateway


class GetDonationGateway(BaseGateway[uuid.UUID, Donation]):

    async def get_by_id(self, donation_id: int) -> DonationModel | None:
        stmt = select(Donation).where(Donation.id == donation_id)
        result = await self._get(
            stmt=stmt,
            error_message=f"Failed to fetch donation by id={donation_id}",
            is_multiple=False,
        )

        return DonationModel(**result.to_dict()) if result else None

    async def get_by_order_id(self, order_id: uuid.UUID) -> DonationModel | None:
        stmt = select(Donation).where(Donation.order_id == order_id)
        result = await self._get(
            stmt=stmt,
            error_message=f"Failed to fetch donation by order_id={order_id}",
            is_multiple=False,
        )

        return DonationModel(**result.to_dict()) if result else None

    async def get_all(self, limit: int = 100, offset: int = 0) -> list[DonationModel]:
        stmt = select(Donation).offset(offset).limit(limit).order_by(Donation.created_at.desc())
        results = await self._get(
            stmt=stmt,
            error_message="Failed to fetch donations list",
            is_multiple=True,
        )

        return [
            DonationModel(**result.to_dict())
            for result in results
        ]

    async def get_by_status(self, status: DonationStatus) -> list[DonationModel]:
        stmt = select(Donation).where(Donation.status == status)
        results = await self._get(
            stmt=stmt,
            error_message=f"Failed to fetch donations by status={status.value}",
            is_multiple=True,
        )

        return [
            DonationModel(**result.to_dict())
            for result in results
        ]

    async def exists_by_order_id(self, order_id: uuid.UUID) -> bool:
        stmt = select(Donation).where(Donation.order_id == order_id)
        return await self._get_exists(
            stmt=stmt,
            error_message=f"Failed to check existence for order_id={order_id}",
        )
