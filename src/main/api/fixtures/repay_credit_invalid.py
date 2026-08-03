

import pytest

from src.main.api.models.repay_request import RepayRequest


@pytest.fixture
def repay_credit_invalid(api_manager, credit_request):
    credit_req_payload, user_req = credit_request
    credit_response = api_manager.user_steps.credit_request(credit_req_payload, user_req)
    credit_repay = RepayRequest(creditId=credit_response.creditId, accountId=credit_response.id, amount=1000)
    return credit_repay, user_req