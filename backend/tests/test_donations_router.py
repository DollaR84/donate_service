from datetime import datetime, timezone
from decimal import Decimal
import uuid
from unittest.mock import AsyncMock, MagicMock

from fastapi import HTTPException, status
import pytest

from api.schemas import DonationCreate, DonationResponse
from api.routes.donations import create_donation


@pytest.fixture
def mock_donation():
    donation = MagicMock()
    donation.id = 1
    donation.order_id = "550e8400-e29b-41d4-a716-446655440000"
    donation.amount = Decimal("100.00")
    donation.currency = "UAH"
    donation.donor_name = "Pavel"
    donation.status = "pending"
    donation.created_at = datetime.now(
        timezone.utc
    )

    donation.dict.return_value = {
        "id": donation.id,
        "order_id": donation.order_id,
        "amount": donation.amount,
        "currency": donation.currency,
        "donor_name": donation.donor_name,
        "status": donation.status,
        "created_at": donation.created_at,
    }
    return donation


@pytest.mark.asyncio
async def test_create_donation_success(mock_donation):
    payload = DonationCreate(amount=Decimal("100.00"), donor_name="Pavel")

    mock_creator = AsyncMock(return_value=mock_donation.order_id)
    mock_getter = AsyncMock(return_value=mock_donation)
    mock_notifier = MagicMock()
    mock_notifier.send_donation_notification = AsyncMock()

    response = await create_donation(
        payload=payload,
        creator=mock_creator,
        getter=mock_getter,
        notifier=mock_notifier,
    )

    mock_creator.assert_called_once()
    mock_getter.assert_called_once_with(mock_donation.order_id)
    mock_notifier.send_donation_notification.assert_called_once_with(
        donation_id=mock_donation.id,
        order_id=mock_donation.order_id,
        amount=mock_donation.amount,
        currency=mock_donation.currency,
        donor_name=mock_donation.donor_name,
    )
    assert isinstance(response, DonationResponse)


@pytest.mark.asyncio
async def test_create_donation_not_found_raises_500():
    payload = DonationCreate(amount=Decimal("100.00"), donor_name="Pavel")

    mock_creator = AsyncMock(return_value=uuid.uuid4())
    mock_getter = AsyncMock(return_value=None)
    mock_notifier = MagicMock()

    with pytest.raises(HTTPException) as exc_info:
        await create_donation(
            payload=payload,
            creator=mock_creator,
            getter=mock_getter,
            notifier=mock_notifier,
        )

    assert exc_info.value.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
    assert exc_info.value.detail == "Failed to retrieve created donation"


@pytest.mark.asyncio
async def test_create_donation_telegram_error_handled(mock_donation):
    payload = DonationCreate(amount=Decimal("100.00"), donor_name="Pavel")

    mock_creator = AsyncMock(return_value=mock_donation.order_id)
    mock_getter = AsyncMock(return_value=mock_donation)

    mock_notifier = MagicMock()
    mock_notifier.send_donation_notification = AsyncMock(
        side_effect=Exception("Telegram Network Error")
    )

    response = await create_donation(
        payload=payload,
        creator=mock_creator,
        getter=mock_getter,
        notifier=mock_notifier,
    )

    assert isinstance(response, DonationResponse)
