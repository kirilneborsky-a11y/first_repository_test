import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.classes import api_manager

@pytest.fixture
def create_user_role_credit(api_manager):
    user_request = CreateUserRequest(username="Kirill1", password="Pas!sw0rd", role='ROLE_CREDIT_SECRET')
    user_response = api_manager.admin_steps.create_user(user_request)
    return user_response, user_request