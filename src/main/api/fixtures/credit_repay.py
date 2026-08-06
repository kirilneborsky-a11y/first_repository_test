import pytest
from src.main.api.models.repay_request import RepayRequest
from src.main.api.models_fixtures.create_repay_data import CreateRepayData


@pytest.fixture
def credit_repay(api_manager, create_user_role_credit, create_account_credit, credit_request):
    user_req = create_user_role_credit.request
    credit_response = api_manager.user_steps.credit_request(credit_request, user_req)
    repay_payload = RepayRequest(creditId=credit_response.creditId, accountId=credit_response.id, amount=credit_response.amount)
    return CreateRepayData(
        request=repay_payload,
        user_request= user_req
    )