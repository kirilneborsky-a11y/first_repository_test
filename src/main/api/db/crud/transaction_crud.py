from sqlalchemy.orm import Session
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.transaction_table import Transaction

class TransactionCrud:
    @staticmethod
    def deposit(db: Session, account: int, amount: float) -> Transaction:
        account = db.query(Account).filter_by(id=account).first()
        if not account:
            raise ValueError("Account not found")

        account.balance += amount

        transaction = Transaction(
            to_account_id=id,
            from_account_id=None,
            credit_id=None,
            amount=amount,
            transaction_type='DEPOSIT',
        )
        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction