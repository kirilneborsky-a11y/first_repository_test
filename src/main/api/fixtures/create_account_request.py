import pytest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models_fixtures.create_account_data import CreateAccountData
from src.main.api.models_fixtures.create_user_data import CreateUserData


@pytest.fixture
def create_account_request(api_manager, create_user_request: CreateUserData) -> CreateAccountData:
    user_req  = create_user_request.request
    account_response = api_manager.user_steps.create_account(user_req)
    inintial_deposit_payload = DepositRequest(accountId=account_response.id, amount=2000)
    account_with_balance = api_manager.user_steps.deposit(inintial_deposit_payload, user_req)
    return CreateAccountData(
        accountId = account_response.id,
        balance = account_with_balance.balance,
        response = account_response
    )
