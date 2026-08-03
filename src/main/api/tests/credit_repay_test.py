import pytest
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.repay_request import RepayRequest

# Импортируем модели SQLAlchemy
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.credit_table import Credit
from src.main.api.db.models.transaction_table import Transaction

@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay_valid(self, api_manager, credit_request, credit_repay, db_session):
        repay_payload, user_req = credit_repay

        # 1. Считываем состояния кредита и аккаунта ДО погашения
        credit_before = db_session.query(Credit).filter_by(id=repay_payload.creditId).first()
        assert credit_before is not None, f"Кредит с id={repay_payload.creditId} не найден в БД!"

        account_before = db_session.query(Account).filter_by(id=credit_before.account_id).first()

        credit_balance_before = credit_before.balance
        account_balance_before = account_before.balance if account_before else 0.0

        # 2. Выполняем API-запрос на погашение
        response = api_manager.user_steps.credit_repay(repay_payload, user_req)

        assert response.creditId == repay_payload.creditId
        assert response.amountDeposited == repay_payload.amount

        # -------------------------------------------------------------
        # 4. ПРОВЕРКИ БАЗЫ ДАННЫХ (DB Assertions)
        # -------------------------------------------------------------
        db_session.expire_all()  # Сбрасываем кэш SQLAlchemy

        # А) Проверяем, что остаток по кредиту уменьшился (приблизился к 0)
        credit_after = db_session.query(Credit).filter_by(id=repay_payload.creditId).first()
        assert credit_after.balance == credit_balance_before + repay_payload.amount

        # Б) Проверяем списание со счета
        account_after = db_session.query(Account).filter_by(id=credit_before.account_id).first()
        assert account_after.balance == account_balance_before - repay_payload.amount
        # В) Проверяем, что создалась запись о транзакции
        tx_in_db = (
            db_session.query(Transaction)
            .filter_by(from_account_id=credit_before.account_id)
            .order_by(Transaction.id.desc())
            .first()
        )
        assert tx_in_db is not None
        assert tx_in_db.amount == repay_payload.amount

    def test_credit_repay_invalid(self, api_manager, repay_credit_invalid, db_session):
        credit_repay_payload, user_req = repay_credit_invalid

        # 1. Фиксируем состояния кредита и счета ДО невалидной попытки погашения
        credit_before = db_session.query(Credit).filter_by(id=credit_repay_payload.creditId).first()
        credit_balance_before = credit_before.balance if credit_before else None

        account_before = None
        if credit_before:
            account_before = db_session.query(Account).filter_by(id=credit_before.account_id).first()
        account_balance_before = account_before.balance if account_before else None

        # 2. Выполняем невалидный запрос (ожидаем ошибку в API)
        api_manager.user_steps.credit_repay_invalid(credit_repay_payload, user_req)

        # -------------------------------------------------------------
        # 3. ПРОВЕРКИ БАЗЫ ДАННЫХ (Убеждаемся, что ничего НЕ изменилось)
        # -------------------------------------------------------------
        db_session.expire_all()  # Сбрасываем кэш SQLAlchemy

        # А) Проверяем, что долг по кредиту остался прежним
        if credit_before:
            credit_after = db_session.query(Credit).filter_by(id=credit_repay_payload.creditId).first()
            assert credit_after.balance == credit_balance_before

        # Б) Проверяем, что деньги со счета не списались
        if account_before:
            account_after = db_session.query(Account).filter_by(id=credit_before.account_id).first()
            assert account_after.balance == account_balance_before

        # В) Проверяем, что не создалась ошибочная транзакция
        if credit_before and credit_before.account_id:
            tx_in_db = (
                db_session.query(Transaction)
                .filter_by(
                    from_account_id=credit_before.account_id,
                    amount=credit_repay_payload.amount
                )
                .order_by(Transaction.id.desc())
                .first()
            )
            assert tx_in_db is None


