import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.deposit_request import deposit_request
from src.main.api.db.models.account_table import Account
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models_fixtures.create_user_data import CreateUserData


@pytest.mark.api
class TestDeposit:
    def test_deposit_create_valid(self,
                                  api_manager: ApiManager,
                                  create_user_request: CreateUserData,
                                  create_account_request: CreateAccountResponse,
                                  deposit_request: DepositRequest,
                                  db_session: Session):


        user_req = create_user_request.request
        initial_balance = create_account_request.balance

        response = api_manager.user_steps.deposit(deposit_request, user_req)

        expected_balance = initial_balance + deposit_request.amount
        #assert response.status_code == 200

        # Ожидаем совпадение ID счёта в запросе и ответе.
        assert deposit_request.accountId == response.id
        # Ожидаем, что бэкенд в теле ответа сразу возвращает клиенту корректный обновлённый баланс
        assert expected_balance == response.balance

        db_session.expire_all()  # Сбрасываем кэш сессии, чтобы сделать честный SELECT

        account_after = db_session.query(Account).filter_by(id=deposit_request.accountId).first()
        # Ожидаем, что balance в таблице account изменился в БД
        assert account_after.balance == expected_balance



    def test_deposit_create_invalid(self,
                                    api_manager: ApiManager,
                                    create_account_request: CreateAccountResponse,
                                    deposit_request: DepositRequest,
                                    db_session: Session):

        response = api_manager.user_steps.deposit_admin_invalid(deposit_request)
        assert response.status_code == 403

        account_after = db_session.query(Account).filter_by(id=deposit_request.accountId).first()
        #баланс счёта в базе данных вообще не изменился
        assert account_after and account_after.balance == create_account_request.balance





