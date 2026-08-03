import pytest

from src.main.api.models.deposit_request import DepositRequest


@pytest.fixture
def deposit_request(api_manager, create_account_request, create_user_request):
    #user_res, user_req = create_user_request
    deposit_request = DepositRequest(accountId=create_account_request.id, amount=1000.5)
    #api_manager.user_steps.deposit(deposit_request, user_req)
    return deposit_request#, user_req
