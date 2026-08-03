import pytest

from src.main.api.db.models.credit_table import Credit
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.credit_request_invalid import credit_request_invalid


from src.main.api.db.models.account_table import Account
from src.main.api.db.models.transaction_table import Transaction

@pytest.mark.api
class TestRequestTest:
    def test_credit_request_valid(self, api_manager, create_account_credit, create_user_role_credit, credit_request, db_session):
        user_response, user_req = create_user_role_credit
        credit_req_data, _ = credit_request

        # 1. Запоминаем баланс аккаунта ДО выдачи кредита
        account_before = db_session.query(Account).filter_by(id=credit_req_data.accountId).first()
        initial_balance = account_before.balance if account_before else 0.0

        response = api_manager.user_steps.credit_request(credit_req_data, user_req)

        assert response.id is not None
        assert credit_req_data.amount == response.amount

        # -------------------------------------------------------------
        # 4. ПРОВЕРКИ БАЗЫ ДАННЫХ (DB Assertions)
        # -------------------------------------------------------------
        db_session.expire_all()  # Сбрасываем кэш SQLAlchemy

        # А) Проверяем, что в таблице 'credit' создалась запись
        credit_in_db = db_session.query(Credit).filter_by(id=response.creditId).first()
        assert credit_in_db is not None, f"Кредит с id={response.creditId} не найден в БД!"
        assert credit_in_db.account_id == credit_req_data.accountId
        assert credit_in_db.amount == credit_req_data.amount

        # Б) Проверяем, что баланс аккаунта увеличлся на сумму кредита
        account_after = db_session.query(Account).filter_by(id=credit_req_data.accountId).first()
        assert account_after is not None
        assert account_after.balance == initial_balance + credit_req_data.amount

        # В) Проверяем, что создалась соответствующая транзакция
        tx_in_db = (
            db_session.query(Transaction)
            .filter_by(to_account_id=credit_req_data.accountId)
            .order_by(Transaction.id.desc())
            .first()
        )
        assert tx_in_db is not None
        assert tx_in_db.amount == credit_req_data.amount
        assert tx_in_db.to_account_id == credit_req_data.accountId

    def test_credit_request_invalid(self, api_manager, create_user_role_credit, create_account_credit, create_account_credit_2, credit_request_invalid, db_session):
        user_response, user_req = create_user_role_credit
        credit_req_data, _ = credit_request_invalid

        # 1. Запоминаем баланс ДО запроса
        account_before = db_session.query(Account).filter_by(id=credit_req_data.accountId).first()
        initial_balance = account_before.balance if account_before else 0.0

        response = api_manager.user_steps.credit_request_invalid(credit_req_data, user_req)

        assert response.status_code == 403 #сервер возвращает 404, а надо чтобы возвращало 403

        # -------------------------------------------------------------
        # 4. ПРОВЕРКА БАЗЫ ДАННЫХ (Убеждаемся, что кредитов и изменений нет)
        # -------------------------------------------------------------
        db_session.expire_all()

        # А) Баланс счета не должен измениться
        account_after = db_session.query(Account).filter_by(id=credit_req_data.accountId).first()
        if account_after:
            assert account_after.balance == initial_balance

        # Б) Новая запись в таблице 'credit' не должна была появиться
        credit_in_db = db_session.query(Credit).filter_by(account_id=credit_req_data.accountId,
                                                          amount=credit_req_data.amount).first()
        assert credit_in_db is None







