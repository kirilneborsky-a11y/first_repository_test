import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models_fixtures.create_user_data import CreateUserData


@pytest.fixture
def create_user_role_credit(api_manager):
    user_req = CreateUserRequest(username="Kirill1", password="Pas!sw0rd", role='ROLE_CREDIT_SECRET')
    user_response = api_manager.admin_steps.create_user(user_req)
    return CreateUserData(
        response=user_response,
        request=user_req
    )