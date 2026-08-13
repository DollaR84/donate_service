from aiogram.filters.callback_data import CallbackData


class DonationCallback(CallbackData, prefix="donation"):
    action: str
    id: int
