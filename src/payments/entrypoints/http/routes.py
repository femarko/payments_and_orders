from fastapi import (
    APIRouter,
    Depends,
)
from payments.shared.dto import (
    MessageResponse,
    PaymentParams,
)
from payments.entrypoints.http.dependencies import (
    get_deposit_payment_uc,
)


payments_router = APIRouter(tags=["Payments"])



@payments_router.post(
    "/deposit-payment",
    status_code=201,
    response_model=MessageResponse,
)
async def deposit_payment(
    payment_id: str,
    order_id: str,
    payment_type: str,
    amount: str,
    currency: str,
    deposit_payment_uc=Depends(get_deposit_payment_uc),
) -> MessageResponse:
    payment_params = PaymentParams(
        id=payment_id,
        order_id=order_id,
        payment_type=payment_type,
        amount=amount,
        currency=currency
    )
    result = deposit_payment_uc.execute(payment_params)
    return result
