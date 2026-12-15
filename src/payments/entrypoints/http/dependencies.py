from fastapi import Depends
from typing import Callable

from payments.config import get_settings
from payments.application.use_cases import (
    DepositPayment,
    RefundPayment,
)
from payments.shared.dto import MessageResponse
from payments.infrastructure.db.sqlalchemy_uow import SqlAlchemyUnitOfWork
from payments.infrastructure.db.sqlalchemy_session import (
    build_engine,
    session_factory,
)
from payments.infrastructure.gateways.acquiring_gateway import BankGateway



def get_sa_uow() -> Callable[..., SqlAlchemyUnitOfWork]:
    engine_built = build_engine(db_url=get_settings().db_url)
    factory = session_factory(engine_built)
    return lambda: SqlAlchemyUnitOfWork(session_factory=factory)


def get_bank_gateway() -> BankGateway:
    bank_gateway = BankGateway(
        api_key=get_settings().bank_api_key,
        base_url=get_settings().bank_api_base_url
    )
    return bank_gateway


def get_deposit_payment_uc(
        uow=Depends(get_sa_uow),
        bank_gateway=Depends(get_bank_gateway)
) -> DepositPayment:
    deposit_payment_uc = DepositPayment(
        uow=uow,
        bank_gateway=bank_gateway,
        response=MessageResponse,
    )
    return deposit_payment_uc


def get_refund_payment_uc(
    uow=Depends(get_sa_uow),
    bank_gateway=Depends(get_bank_gateway)        
) -> RefundPayment:
    refund_payment_uc=RefundPayment(
        uow=uow,
        bank_gateway=bank_gateway,
        response=MessageResponse,
    )
    return refund_payment_uc
