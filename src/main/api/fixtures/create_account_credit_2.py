import pytest
from src.main.api.models_fixtures.create_account_data import CreateAccountData


@pytest.fixture
def create_account_credit_2(api_manager, create_user_role_credit):
    user_req = create_user_role_credit.request
    account_response = api_manager.user_steps.create_account(user_req)
    return CreateAccountData(
        accountId = account_response.id,
        balance = account_response.balance,
        response = account_response
    )

