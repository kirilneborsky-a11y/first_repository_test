from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse


class CreateUserData(BaseModel):
    response: CreateUserResponse
    request: CreateUserRequest
