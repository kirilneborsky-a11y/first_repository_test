import pytest

from src.main.api.models.deposit_request import DepositRequest


@pytest.fixture
def deposit_request(api_manager, create_account_request, create_user_request):
    deposit_request = DepositRequest(accountId=create_account_request.accountId, amount=1000.5)
    return deposit_request