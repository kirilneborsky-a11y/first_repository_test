from src.main.api.fixtures.create_user_request import create_user_request
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.repay_request import RepayRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response=ValidateCrudRequester(
            RequestSpecs.headers_auth(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_create()
        ).post(create_user_request)
        return response

    def deposit(self, deposit_request: DepositRequest, user_req: CreateUserRequest):
        response=ValidateCrudRequester(
            RequestSpecs.headers_auth(username=user_req.username, password=user_req.password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def deposit_admin_invalid(self, deposit_request: DepositRequest):
        response=CrudRequester(
            RequestSpecs.headers_auth(username="admin", password="123456"),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_forbidden()
        ).post(deposit_request)
        return response

    def transfer(self, transfer_request: TransferRequest, create_user_request: CreateUserRequest):
        response=ValidateCrudRequester(
            RequestSpecs.headers_auth(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def transfer_invalid(self, transfer_request: TransferRequest):
        response=CrudRequester(
            RequestSpecs.unauth_headers(),
            Endpoint.TRANSFER_DEPOSIT,
            ResponseSpecs.request_unauthorized()
        ).post(transfer_request)
        return response

    def credit_request(self,credit_request_request: CreditRequestRequest, create_user_role_credit: CreateUserRequest):
        response=ValidateCrudRequester(
            RequestSpecs.headers_auth(username=create_user_role_credit.username, password=create_user_role_credit.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_create()
        ).post(credit_request_request)
        return response

    def credit_request_invalid(self,credit_request_request: CreditRequestRequest, create_user_role_credit: CreateUserRequest):
        response=CrudRequester(
            RequestSpecs.headers_auth(username=create_user_role_credit.username, password=create_user_role_credit.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_forbidden()
        ).post(credit_request_request)
        return response

    def credit_repay(self, repay_request: RepayRequest, user_req: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.headers_auth(username=user_req.username, password=user_req.password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(repay_request)
        return response

    def credit_repay_invalid(self, repay_request: RepayRequest, user_req: CreateUserRequest):
        response=CrudRequester(
            RequestSpecs.headers_auth(username=user_req.username, password=user_req.password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_unprocessable()
        ).post(repay_request)
        return response
