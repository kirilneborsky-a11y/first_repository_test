import pytest

from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.transfer_request import TransferRequest


@pytest.fixture
def transfer_request(api_manager, create_user_request, create_account_request, create_account_request_2):
    user_response, user_req = create_user_request
    deposit = DepositRequest(
        accountId=create_account_request.id, amount= 1000.0
    )
    api_manager.user_steps.deposit(deposit, user_req)

    transfer_request = TransferRequest(fromAccountId=create_account_request.id, toAccountId=create_account_request_2.id, amount=500)
    return transfer_request