from typing import Optional

from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse


class CreateAccountData(BaseModel):
    accountId : int
    balance: float
    response: CreateAccountResponse


