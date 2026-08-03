from src.main.api.foundation.endpoint import EndpointConfiguration
from typing import Callable, Dict


#тут хранится вся инфа из деректории specs
class HttpRequester:
    def __init__(self, request_spec: Dict, endpoint: EndpointConfiguration, response_spec: Callable):
        self.request_spec = request_spec
        self.endpoint = endpoint
        self.response_spec = response_spec