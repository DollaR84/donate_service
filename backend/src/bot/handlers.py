from aiogram import Router
from aiogram.types import CallbackQuery, Message
from dishka.integrations.aiogram import FromDishka

from application import interactors
from application.types import DonationStatus

from .schemas import DonationCallback


router = Router()


@router.callback_query(DonationCallback.filter())
async def handle_donation_decision(
    callback: CallbackQuery,
    callback_data: DonationCallback,
    getter: FromDishka[interactors.GetDonationById],
    updator: FromDishka[interactors.UpdateDonationStatus],
) -> None:
    donation_id = callback_data.id
    action = callback_data.action

    donation = await getter(donation_id)

    if not donation:
        await callback.answer("Error: donation not found in the database!", show_alert=True)
        return

    if donation.status != DonationStatus.PENDING:
        await callback.answer("The decision on this donation has already been made!", show_alert=True)

        if isinstance(callback.message, Message):
            await callback.message.edit_reply_markup(reply_markup=None)
        return

    new_status = DonationStatus.APPROVED if action == "approve" else DonationStatus.REJECTED
    await updator(donation.order_id, new_status)

    status_label = "APPROVED ✅" if new_status == DonationStatus.APPROVED else "REJECTED ❌"

    updated_message = (
        f"<b>Donation processed</b>\n\n"
        f"<b>ID order:</b> <code>{donation.order_id}</code>\n"
        f"<b>Donor:</b> {donation.donor_name}\n"
        f"<b>Amount:</b> {donation.amount} {donation.currency.value}\n\n"
        f"<b>Status:</b> {status_label}"
    )

    if isinstance(callback.message, Message):
        await callback.message.edit_text(
            text=updated_message,
            reply_markup=None,
            parse_mode="HTML",
        )

    await callback.answer(f"Status has be changed on {status_label}")
