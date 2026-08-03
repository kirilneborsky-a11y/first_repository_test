import pytest

from src.main.api.models.credit_request_request import CreditRequestRequest


@pytest.fixture
def credit_request_invalid(api_manager, create_account_credit, create_user_role_credit, create_account_credit_2):
    user_response, user_req = create_user_role_credit
    credit_request = CreditRequestRequest(accountId=create_account_credit.id, amount=5000, termMonths=12)
    api_manager.user_steps.credit_request(credit_request, user_req)
    credit_request_invalid = CreditRequestRequest(accountId=create_account_credit_2.id, amount=7000, termMonths=12)
    return credit_request_invalid, user_req
