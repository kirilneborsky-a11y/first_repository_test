import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.classes import api_manager

@pytest.fixture
def create_user_request(api_manager):
    user_req = RandomModelGenerator.generate(CreateUserRequest)
    user_response = api_manager.admin_steps.create_user(user_req)
    return user_response, user_req