import requests

from src.main.api.configs.config import Config
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse

class RequestSpecs:
    @staticmethod
    def headers_base():
        return {
                "accept": "application/json",
                'Content-Type': 'application/json'
            }

    @staticmethod
    def headers_auth(password, username):
        headers_response = LoginUserRequest(username=username, password=password)
        response = requests.post(
            url=f'{Config.fetch("backendUrl")}/auth/token/login',
            json=headers_response.model_dump(),
            headers=RequestSpecs.headers_base()
        )
        if response.status_code == 200:
            response_data = LoginUserResponse(**response.json())
            token = response_data.token
            headers = RequestSpecs.headers_base()
            headers['Authorization'] = 'Bearer ' + token
            return headers
        raise Exception('fail to login')

    @staticmethod
    def unauth_headers():
        headers = RequestSpecs.headers_base()
        headers['Authorization'] = 'Bearer invalid_fake_token_12345'
        return headers

