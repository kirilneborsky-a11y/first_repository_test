import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.db.models.account_table import Account
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:
    def test_transfer_create_valid(self,
                                   api_manager: ApiManager,
                                   create_user_request: tuple[CreateUserRequest, CreateUserResponse],
                                   transfer_request: TransferRequest,
                                   create_account_request,
                                   create_account_request_2,
                                   db_session: Session):

        user_req = create_user_request.request
        response = api_manager.user_steps.transfer(transfer_request, user_req)

        #assert response.status_code == 200

        # Ожидалось что счет-запрос от отправителя равен счету в ответе от сервера
        assert transfer_request.fromAccountId == response.fromAccountId
        # Ожидалось что счет получателя равен счету в ответе от сервера
        assert transfer_request.toAccountId == response.toAccountId


        from_acc_after = db_session.query(Account).filter_by(id=transfer_request.fromAccountId).first()
        to_acc_after = db_session.query(Account).filter_by(id=transfer_request.toAccountId).first()


        # Ожидалось что баланс на счете отправителя после перевода равен разности суммы перевода от изначальной суммы
        assert from_acc_after and from_acc_after.balance == create_account_request.balance - transfer_request.amount
        # Ожидалось что баланс на счете получателя после перевода равен сымме перевода и изначальной суммы на счету
        assert to_acc_after and to_acc_after.balance == create_account_request_2.balance + transfer_request.amount

    def test_transfer_create_invalid(self,
                                     api_manager: ApiManager,
                                     transfer_request: TransferRequest,
                                     create_account_request,
                                     create_account_request_2,
                                     db_session: Session): #если пользователь не авторизован

        response = api_manager.user_steps.transfer_invalid(transfer_request)

        #проверка статус кода
        assert response.status_code == 401

        from_acc_after = db_session.query(Account).filter_by(id=transfer_request.fromAccountId).first()
        to_acc_after = db_session.query(Account).filter_by(id=transfer_request.toAccountId).first()

        #Ожидалось что счет отправителя не изменился
        assert from_acc_after and from_acc_after.balance == create_account_request.balance
        #Ожидалось что счет получателся не изменился
        assert to_acc_after and to_acc_after.balance == create_account_request_2.balance





