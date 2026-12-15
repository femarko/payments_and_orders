from fastapi import Depends
from fastapi.testclient import TestClient

from payments.main import app
from payments.entrypoints.http.dependencies import (
    get_deposit_payment_uc,
    get_refund_payment_uc,
    get_sa_uow,
    get_bank_gateway,
)
from payments.application.use_cases import (
    DepositPayment,
    RefundPayment,
)
from payments.infrastructure.db.sqlalchemy_uow import SqlAlchemyUnitOfWork
from payments.infrastructure.gateways.acquiring_gateway import BankGateway



@app.get("/")
async def try_dependencies(
    deposit_payment_uc=Depends(get_deposit_payment_uc),
    refund_payment_uc=Depends(get_refund_payment_uc),
    sa_uow=Depends(get_sa_uow),
    bank_gateway=Depends(get_bank_gateway),
) -> dict[str, str]:
    return {
        "deposit_payment_uc": type(deposit_payment_uc).__name__,
        "refund_payment_uc": type(refund_payment_uc).__name__,
        "sa_uow": type(sa_uow()).__name__,
        "bank_gateway": type(bank_gateway).__name__,
    }



client = TestClient(app)


def test_try_dependencies():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "deposit_payment_uc": DepositPayment.__name__,
        "refund_payment_uc": RefundPayment.__name__,
        "sa_uow": SqlAlchemyUnitOfWork.__name__,
        "bank_gateway": BankGateway.__name__,
    }
