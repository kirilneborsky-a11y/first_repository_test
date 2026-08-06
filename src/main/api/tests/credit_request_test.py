import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.credit_request_invalid import credit_request_invalid
from src.main.api.db.models.account_table import Account
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models_fixtures.create_account_data import CreateAccountData
from src.main.api.models_fixtures.create_user_data import CreateUserData


@pytest.mark.api
class TestRequestTest:
    def test_credit_request_valid(self, api_manager: ApiManager,
                                  create_account_credit: CreateAccountResponse,
                                  create_user_role_credit: CreateUserData,
                                  credit_request: CreditRequestRequest,
                                  db_session: Session):

        user_req = create_user_role_credit.request
        response = api_manager.user_steps.credit_request(credit_request, user_req)

        assert credit_request.amount == response.amount

        account_after = db_session.query(Account).filter_by(id=credit_request.accountId).first()
        sum_balance = create_account_credit.balance + credit_request.amount
        # Ожидаем, что баланс аккаунта увеличлся на сумму кредита
        assert account_after and account_after.balance == sum_balance

    def test_credit_request_invalid(self, api_manager: ApiManager,
                                    create_user_role_credit: CreateUserRequest,
                                    create_account_credit: CreateAccountData,
                                    create_account_credit_2: CreateAccountData,
                                    credit_request_invalid: CreditRequestRequest,
                                    db_session: Session):

        user_req = create_user_role_credit.request
        # Ожидаем что нельзя взять второй кредит на второй счет, если у тебя есть кредит на первом счете
        response = api_manager.user_steps.credit_request_invalid(credit_request_invalid, user_req)
        # Ошибка в бекенде, сервер возвращает 404, а надо чтобы возвращало 403
        assert response.status_code == 403

        # А) Баланс счета не должен измениться
        account_after = db_session.query(Account).filter_by(id=credit_request_invalid.accountId).first()
        # Ожидаем, что в БД баланс остался исходным
        assert account_after and account_after.balance == create_account_credit.balance






