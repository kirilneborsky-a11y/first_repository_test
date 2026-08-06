from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.repay_request import RepayRequest


class CreateRepayData(BaseModel):
    request: RepayRequest
    user_request: CreateUserRequest