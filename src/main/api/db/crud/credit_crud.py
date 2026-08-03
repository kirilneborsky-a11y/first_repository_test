from sqlalchemy.orm import Session
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.credit_table import Credit
from src.main.api.db.models.transaction_table import Transaction


class CreditCrud:
    @staticmethod
    def get_credit_by_id(db: Session, credit_id: int) -> Credit | None:
        """Получение кредита по ID."""
        return db.query(Credit).filter_by(id=credit_id).first()

    @staticmethod
    def create_credit(db: Session, account_id: int, amount: float, term_months: int) -> Credit:
        """
        Выдача кредита:
        1. Создается запись в credit.
        2. Пополняется balance счета (account).
        3. Создается запись в transaction (credit_id, to_account_id, amount).
        """
        account = db.query(Account).filter_by(id=account_id).first()
        if not account:
            raise ValueError(f"Account with id={account_id} not found")

        # 1. Создаем сам кредит (изначальный остаток balance равен полной сумме amount)
        credit = Credit(
            account_id=account_id,
            amount=amount,
            term_months=term_months,
            balance=amount
        )
        db.add(credit)
        db.flush()  # Вызываем flush, чтобы у credit сгенерировался credit.id до commit

        # 2. Увеличиваем баланс аккаунта
        account.balance += amount

        # 3. Фиксируем транзакцию выдачи кредита
        transaction = Transaction(
            to_account_id=account_id,
            from_account_id=None,
            credit_id=credit.id,
            amount=amount,
            transaction_type='credit'  # или 'CREDIT' / 'CREDIT_ISSUE' в зависимости от вашего приложения
        )
        db.add(transaction)

        db.commit()
        db.refresh(credit)
        return credit

    @staticmethod
    def repay_credit(db: Session, credit_id: int, repay_amount: float) -> Credit:
        """
        Погашение кредита (repay):
        1. Уменьшается остаток по кредиту (credit.balance).
        2. Списываются средства со счета (account.balance).
        3. Создается запись в transaction.
        """
        credit = db.query(Credit).filter_by(id=credit_id).first()
        if not credit:
            raise ValueError(f"Credit with id={credit_id} not found")

        account = db.query(Account).filter_by(id=credit.account_id).first()
        if not account:
            raise ValueError(f"Account with id={credit.account_id} not found")

        if account.balance < repay_amount:
            raise ValueError("Insufficient funds on account balance to repay credit")

        # 1. Уменьшаем остаток долга по кредиту
        credit.balance -= repay_amount

        # 2. Списываем сумму со счета
        account.balance -= repay_amount

        # 3. Фиксируем транзакцию погашения
        transaction = Transaction(
            to_account_id=None,
            from_account_id=account.id,
            credit_id=credit.id,
            amount=repay_amount,
            transaction_type='repay'
        )
        db.add(transaction)

        db.commit()
        db.refresh(credit)
        return credit