import pytest

from src.main.api.classes import api_manager
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def create_account_request_2(api_manager, create_user_request):
    user_response, user_req = create_user_request
    account_response_2 = api_manager.user_steps.create_account(user_req)
    return account_response_2
