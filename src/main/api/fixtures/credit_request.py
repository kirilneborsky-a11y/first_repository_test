import pytest

from src.main.api.models.credit_request_request import CreditRequestRequest


@pytest.fixture
def credit_request(api_manager, create_account_credit, create_user_role_credit):
    user_response, user_req = create_user_role_credit
    credit_request = CreditRequestRequest(accountId=create_account_credit.id, amount=5000, termMonths=12)
    return credit_request, user_req
