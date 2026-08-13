from decimal import Decimal
import uuid
from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest

from application.services import TelegramNotifierService


@pytest.fixture
def mock_config() -> MagicMock:
    config = MagicMock()
    config.token.get_secret_value.return_value = "123456:ABC-DEF1234ghIkl"
    config.admin_chat_id = 987654321
    return config


@pytest.fixture
def mock_currency() -> MagicMock:
    currency = MagicMock()
    currency.value = "UAH"
    return currency


def test_telegram_notifier_url(mock_config: MagicMock):
    service = TelegramNotifierService(config=mock_config)
    expected_url = "https://api.telegram.org/bot123456:ABC-DEF1234ghIkl/sendMessage"
    
    assert service.url == expected_url


@pytest.mark.asyncio
@patch("httpx.AsyncClient.post", new_callable=AsyncMock)
async def test_send_donation_notification_success(
    mock_post: AsyncMock,
    mock_config: MagicMock,
    mock_currency: MagicMock,
):
    service = TelegramNotifierService(config=mock_config)

    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_post.return_value = mock_response

    donation_id = 42
    order_id = uuid.uuid4()
    amount = Decimal("250.00")
    donor_name = "Alex"

    await service.send_donation_notification(
        donation_id=donation_id,
        order_id=order_id,
        amount=amount,
        currency=mock_currency,
        donor_name=donor_name,
    )

    mock_post.assert_called_once()
    call_args = mock_post.call_args
    called_url = call_args[0][0]
    payload = call_args[1]["json"]

    assert called_url == service.url
    assert payload["chat_id"] == 987654321
    assert payload["parse_mode"] == "HTML"
    assert str(order_id) in payload["text"]
    assert donor_name in payload["text"]
    assert "250.00 UAH" in payload["text"]

    keyboard = payload["reply_markup"]["inline_keyboard"][0]
    assert keyboard[0]["text"] == "✅ approve"
    assert keyboard[1]["text"] == "❌ Reject"


@pytest.mark.asyncio
@patch("httpx.AsyncClient.post", new_callable=AsyncMock)
async def test_send_donation_notification_http_error(
    mock_post: AsyncMock,
    mock_config: MagicMock,
    mock_currency: MagicMock,
):
    service = TelegramNotifierService(config=mock_config)

    mock_response = MagicMock()
    mock_response.status_code = 400
    mock_response.text = '{"ok": false, "description": "Bad Request: chat not found"}'

    mock_response.raise_for_status.side_effect = httpx.HTTPStatusError(
        message="Client Error",
        request=MagicMock(),
        response=mock_response,
    )
    mock_post.return_value = mock_response

    with pytest.raises(httpx.HTTPStatusError):
        await service.send_donation_notification(
            donation_id=1,
            order_id=uuid.uuid4(),
            amount=Decimal("100.00"),
            currency=mock_currency,
            donor_name="Test",
        )
