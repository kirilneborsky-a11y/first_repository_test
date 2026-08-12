import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.db.models.credit_table import Credit
from src.main.api.models_fixtures.create_repay_data import CreateRepayData


@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay_valid(self,
                                api_manager: ApiManager,
                                credit_request: CreditRequestRequest,
                                credit_repay: CreateRepayData,
                                db_session: Session):

        repay_payload = credit_repay.request
        user_req = credit_repay.user_request

        response = api_manager.user_steps.credit_repay(repay_payload, user_req)

        #assert response.status_code == 200
        # Убеждаемся, что бэкенд погасил именно тот кредит, за который вы платили.
        assert response.creditId == repay_payload.creditId
        #Убеждаемся, что бэкенд принял и зарегистрировал ровно ту сумму, которую вы перевели
        assert response.amountDeposited == repay_payload.amount


        credit_after = db_session.query(Credit).filter_by(id=repay_payload.creditId).first()
        zero = credit_request.amount - repay_payload.amount
        # Ожидаем, полное погашение кредита в ноль
        assert credit_after and credit_after.balance == zero


    def test_credit_repay_invalid(self,
                                  api_manager: ApiManager,
                                  repay_credit_invalid: CreateRepayData,
                                  db_session: Session,
                                  create_account_request):
        repay_payload = repay_credit_invalid.request
        user_req = repay_credit_invalid.user_request

        response = api_manager.user_steps.credit_repay_invalid(repay_payload, user_req)
        assert response.status_code == 422

        credit_after = db_session.query(Credit).filter_by(id=repay_payload.creditId).first()
        #Ожидаем, что баланс будет равен долгу
        assert credit_after and credit_after.balance == -credit_after.amount


