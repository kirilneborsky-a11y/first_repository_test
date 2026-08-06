import pytest
from src.main.api.models_fixtures.create_account_data import CreateAccountData


@pytest.fixture
def create_account_request_2(api_manager, create_user_request):
    user_req  = create_user_request.request
    account_response_2 = api_manager.user_steps.create_account(user_req)
    return CreateAccountData(
        accountId = account_response_2.id,
        balance = account_response_2.balance,
        response = account_response_2
    )
