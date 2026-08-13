from decimal import Decimal
import logging
import uuid

import httpx

from application.types import CurrencyType
from bot.schemas import DonationCallback
from core.config.base import TelegramConfig


logger = logging.getLogger(__name__)


class TelegramNotifierService:

    def __init__(self, config: TelegramConfig):
        self.config = config

        self.base_url = "https://api.telegram.org"

    @property
    def url(self) -> str:
        token = self.config.token.get_secret_value()
        return f"{self.base_url}/bot{token}/sendMessage"

    async def send_donation_notification(
        self,
        donation_id: int,
        order_id: uuid.UUID,
        amount: Decimal,
        currency: CurrencyType,
        donor_name: str,
    ) -> None:
        message = (
            f"<b>New donation!</b>\n\n"
            f"<b>ID order:</b> <code>{order_id}</code>\n"
            f"<b>Donor:</b> {donor_name}\n"
            f"<b>Amount:</b> {amount} {currency.value}"
        )

        reply_markup = {
            "inline_keyboard": [[
                {
                    "text": "✅ approve",
                    "callback_data": DonationCallback(action="approve", id=donation_id).pack()
                },
                {
                    "text": "❌ Reject",
                    "callback_data": DonationCallback(action="reject", id=donation_id).pack()
                }
            ]]
        }

        payload = {
            "chat_id": self.config.admin_chat_id,
            "text": message,
            "parse_mode": "HTML",
            "reply_markup": reply_markup
        }

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(self.url, json=payload)
            if response.status_code != 200:
                logger.error("Telegram API Error [%d]: %s", response.status_code, response.text)
            response.raise_for_status()
