from typing import Optional, Type
from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from enum import Enum
from dataclasses import dataclass
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.credit_request_response import CreditRequestResponse
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.deposit_response import DepositResponse
from src.main.api.models.repay_request import RepayRequest
from src.main.api.models.repay_response import RepayResponse
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.transfer_response import TransferResponse


#тут хранится url, ответы от сервера и запросы

@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]

class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model = CreateUserRequest,
        url = '/admin/create',
        response_model = CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model = None,
        url = '/admin/users',
        response_model = None
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url='/account/create',
        response_model = CreateAccountResponse
    )

    CREATE_DEPOSIT = EndpointConfiguration(
        request_model = DepositRequest,
        url = '/account/deposit',
        response_model= DepositResponse
    )

    TRANSFER_DEPOSIT = EndpointConfiguration(
        request_model = TransferRequest,
        url = '/account/transfer',
        response_model = TransferResponse
    )

    CREDIT_REQUEST = EndpointConfiguration(
        request_model= CreditRequestRequest,
        url = '/credit/request',
        response_model= CreditRequestResponse
    )

    CREDIT_REPAY = EndpointConfiguration(
        request_model= RepayRequest,
        url = '/credit/repay',
        response_model= RepayResponse
    )