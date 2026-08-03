import pytest
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.deposit_request import deposit_request

from src.main.api.db.models.account_table import Account
from src.main.api.db.models.transaction_table import Transaction


@pytest.mark.api
class TestDeposit:
    def test_deposit_create_valid(self, api_manager, create_user_request, create_account_request, deposit_request, db_session):
        user_response, user_req = create_user_request

        account_before = db_session.query(Account).filter_by(id=deposit_request.accountId).first()
        initial_balance = account_before.balance if account_before else 0.0

        response = api_manager.user_steps.deposit(deposit_request, user_req)

        assert deposit_request.accountId == response.id
        assert deposit_request.amount == response.balance

        db_session.expire_all()  # Сбрасываем кэш сессии, чтобы сделать честный SELECT

        # А) Проверяем, что balance в таблице account изменился в БД
        account_after = db_session.query(Account).filter_by(id=deposit_request.accountId).first()
        assert account_after is not None
        assert account_after.balance == initial_balance + deposit_request.amount

        # Б) Проверяем, что в таблице transaction появилось подтверждение записи
        tx_in_db = (
            db_session.query(Transaction)
            .filter_by(to_account_id=deposit_request.accountId)
            .order_by(Transaction.id.desc())
            .first()
        )

        assert tx_in_db is not None
        assert tx_in_db.amount == deposit_request.amount
        assert tx_in_db.transaction_type.lower() == "deposit"

    def test_deposit_create_invalid(self, api_manager, deposit_request, db_session): #тест на то, может ли админ создать счет
        # 1. Запоминаем баланс аккаунта ДО попытки депозита
        account_before = db_session.query(Account).filter_by(id=deposit_request.accountId).first()
        initial_balance = account_before.balance if account_before else 0.0

        response = api_manager.user_steps.deposit_admin_invalid(deposit_request)
        assert response.status_code == 403

        # 4. ПРОВЕРКА БАЗЫ ДАННЫХ (Убеждаемся, что данные НЕ изменились)
        # -------------------------------------------------------------
        db_session.expire_all()

        # А) Проверяем, что баланс счета остался прежним
        account_after = db_session.query(Account).filter_by(id=deposit_request.accountId).first()
        if account_after:
            assert account_after.balance == initial_balance

        # Б) Проверяем, что не создалось транзакции для этого депозита
        tx_in_db = (
            db_session.query(Transaction)
            .filter_by(to_account_id=deposit_request.accountId, amount=deposit_request.amount)
            .order_by(Transaction.id.desc())
            .first()
        )
        assert tx_in_db is None  # Записи быть не должно!



