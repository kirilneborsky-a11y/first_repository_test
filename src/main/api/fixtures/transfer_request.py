import pytest
from src.main.api.models.transfer_request import TransferRequest


@pytest.fixture
def transfer_request(api_manager, create_user_request, create_account_request, create_account_request_2):
    transfer_request = TransferRequest(fromAccountId=create_account_request.accountId, toAccountId=create_account_request_2.accountId, amount=500)
    return transfer_request