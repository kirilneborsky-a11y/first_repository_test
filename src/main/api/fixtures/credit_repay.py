import pytest

from src.main.api.models import credit_request_response
from src.main.api.models.repay_request import RepayRequest


@pytest.fixture
def credit_repay(api_manager, create_user_role_credit, create_account_credit, credit_request):
    user_response, user_req = create_user_role_credit
    credit_req_payload, _ = credit_request
    credit_response = api_manager.user_steps.credit_request(credit_req_payload, user_req)
    credit_repay = RepayRequest(creditId=credit_response.creditId, accountId=credit_response.id, amount=credit_response.amount)
    return credit_repay, user_req