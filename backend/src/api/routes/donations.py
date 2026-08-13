import logging
import uuid

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, HTTPException, status

from application import dto
from application import interactors
from application.services import LiqPayService, TelegramNotifierService
from application.types import DonationStatus

from ..schemas import DonationCreate, DonationResponse, WebhookPayload, WebhookResponse


router = APIRouter(prefix="/donations", route_class=DishkaRoute)
logger = logging.getLogger(__name__)


@router.post(
    "/",
    response_model=DonationResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_donation(
    payload: DonationCreate,
    creator: FromDishka[interactors.CreateDonation],
    getter: FromDishka[interactors.GetDonationByOrderId],
    notifier: FromDishka[TelegramNotifierService],
) -> DonationResponse:
    data = dto.NewDonationData(**payload.model_dump())
    order_id = await creator(data)
    donation = await getter(order_id)

    if not donation:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve created donation"
        )

    try:
        await notifier.send_donation_notification(
            donation_id=donation.id,
            order_id=donation.order_id,
            amount=donation.amount,
            currency=donation.currency,
            donor_name=donation.donor_name
        )
    except Exception as e:
        logger.error("Failed to send Telegram notification: %s", str(e))

    return DonationResponse(**donation.dict())


@router.post(
    "/webhook/payment",
    response_model=WebhookResponse,
    status_code=status.HTTP_200_OK,
)
async def payment_webhook(
    payload: WebhookPayload,
    creator: FromDishka[interactors.CreatePaymentEvent],
    getter: FromDishka[interactors.GetDonationByOrderId],
    updator: FromDishka[interactors.UpdateDonationStatus],
    liqpay: FromDishka[LiqPayService],
) -> WebhookResponse:
    is_valid = liqpay.verify_signature(payload.data, payload.signature)

    if not is_valid:
        data = dto.NewPaymentEventData(
            order_id=None,
            data=payload.data,
            signature=payload.signature,
            is_valid=False,
            processing_result="Invalid signature",
        )
        await creator(data)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid signature"
        )

    try:
        decoded = liqpay.decode_data(payload.data)
        raw_order_id = decoded.get("order_id")
        parsed_order_id = uuid.UUID(raw_order_id) if raw_order_id else None
        payment_status = decoded.get("status")
    except Exception as e:
        data = dto.NewPaymentEventData(
            order_id=None,
            data=payload.data,
            signature=payload.signature,
            is_valid=True,
            processing_result=f"Data parsing error: {str(e)}"
        )
        await creator(data)
        raise HTTPException(
            status_code=400,
            detail="Invalid data payload"
        ) from e

    if not parsed_order_id:
        res_msg = "Order ID missing in webhook data"
        data = dto.NewPaymentEventData(
            order_id=None,
            data=payload.data,
            signature=payload.signature,
            is_valid=True,
            processing_result=res_msg,
        )
        await creator(data)
        return WebhookResponse(status="error", message=res_msg)

    donation = await getter(parsed_order_id)
    if not donation:
        res_msg = f"Donation with order_id={parsed_order_id} not found"
        data = dto.NewPaymentEventData(
            order_id=parsed_order_id,
            data=payload.data,
            signature=payload.signature,
            is_valid=True,
            processing_result=res_msg,
        )
        await creator(data)
        return WebhookResponse(status="ignored", message=res_msg)

    is_successful_payment = payment_status in ("success", "sandbox")
    if donation.status == DonationStatus.PAID:
        res_msg = "Idempotent response: donation is already marked as paid"
    elif is_successful_payment and donation.status == DonationStatus.APPROVED:
        await updator(parsed_order_id, DonationStatus.PAID)
        res_msg = "Status successfully updated from APPROVED to PAID"
    else:
        res_msg = (
            f"Ignored: payment_status='{payment_status}', "
            f"'{donation.status.value}' (must be 'approved')"
        )

    data = dto.NewPaymentEventData(
        order_id=parsed_order_id,
        data=payload.data,
        signature=payload.signature,
        is_valid=True,
        processing_result=res_msg,
    )
    await creator(data)

    return WebhookResponse(status="ok", message=res_msg)
