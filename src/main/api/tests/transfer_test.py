import pytest
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.transaction_table import Transaction

@pytest.mark.api
class TestTransfer:
    def test_transfer_create_valid(self, api_manager, create_user_request, transfer_request, db_session):
        user_response, user_req = create_user_request

        # 1. Фиксируем балансы ДО перевода
        from_acc_before = db_session.query(Account).filter_by(id=transfer_request.fromAccountId).first()
        to_acc_before = db_session.query(Account).filter_by(id=transfer_request.toAccountId).first()

        from_balance_before = from_acc_before.balance if from_acc_before else 0.0
        to_balance_before = to_acc_before.balance if to_acc_before else 0.0

        # 2. Выполняем запрос к API
        response = api_manager.user_steps.transfer(transfer_request, user_req)

        assert transfer_request.fromAccountId == response.fromAccountId
        assert transfer_request.toAccountId == response.toAccountId

        # 4. Assertions базы данных
        db_session.expire_all()  # Сбрасываем кэш SQLAlchemy

        # А) Проверяем списание у отправителя
        from_acc_after = db_session.query(Account).filter_by(id=transfer_request.fromAccountId).first()
        assert from_acc_after.balance == from_balance_before - transfer_request.amount

        # Б) Проверяем зачисление у получателя
        to_acc_after = db_session.query(Account).filter_by(id=transfer_request.toAccountId).first()
        assert to_acc_after.balance == to_balance_before + transfer_request.amount

        # В) Проверяем запись в таблице transaction
        tx_in_db = (
            db_session.query(Transaction)
            .filter_by(
                from_account_id=transfer_request.fromAccountId,
                to_account_id=transfer_request.toAccountId,
            )
            .order_by(Transaction.id.desc())
            .first()
        )

        assert tx_in_db is not None
        assert tx_in_db.amount == transfer_request.amount
        assert tx_in_db.transaction_type.lower() == "transfer"

    def test_transfer_create_invalid(self, api_manager, transfer_request, db_session): #если пользователь не авторизован

        # 1. Фиксируем балансы ДО попытки перевода
        from_acc_before = db_session.query(Account).filter_by(id=transfer_request.fromAccountId).first()
        to_acc_before = db_session.query(Account).filter_by(id=transfer_request.toAccountId).first()

        from_balance_before = from_acc_before.balance if from_acc_before else 0.0
        to_balance_before = to_acc_before.balance if to_acc_before else 0.0

        # 2. Отправляем невалидный запрос
        response = api_manager.user_steps.transfer_invalid(transfer_request)

        assert response.status_code == 401

        # 4. Проверяем, что в БД ничего НЕ изменилось
        db_session.expire_all()

        from_acc_after = db_session.query(Account).filter_by(id=transfer_request.fromAccountId).first()
        to_acc_after = db_session.query(Account).filter_by(id=transfer_request.toAccountId).first()

        if from_acc_after:
            assert from_acc_after.balance == from_balance_before
        if to_acc_after:
            assert to_acc_after.balance == to_balance_before

        # Проверяем отсутствие ошибочной транзакции
        tx_in_db = (
            db_session.query(Transaction)
            .filter_by(
                from_account_id=transfer_request.fromAccountId,
                to_account_id=transfer_request.toAccountId,
                amount=transfer_request.amount,
            )
            .first()
        )
        assert tx_in_db is None



