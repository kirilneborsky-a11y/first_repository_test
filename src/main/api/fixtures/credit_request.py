import pytest

from src.main.api.models.credit_request_request import CreditRequestRequest



@pytest.fixture
def credit_request(api_manager, create_account_credit, create_user_role_credit):
    credit_request = CreditRequestRequest(accountId=create_account_credit.accountId, amount=5000, termMonths=12)
    return CreditRequestRequest(
        accountId = credit_request.accountId,
        amount = credit_request.amount,
        termMonths = credit_request.termMonths
    )
