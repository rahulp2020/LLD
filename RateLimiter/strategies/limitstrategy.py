import time
from abc import ABC, abstractmethod
from RateLimiter.model.config import Config
from RateLimiter.model.data import Data
from RateLimiter.utils.tokenexception import TokenBucketException


class Strategy(ABC):
    @abstractmethod
    def execute(self, request, request_count):
        pass


class TokenBucket(Strategy):
    def __init__(self):
        self.token_rate = Config.token_rate
        self.limit = Config.limit

    def execute(self, request, request_count):
        try:
            if request.user_id not in request_count:
                data = Data(self.limit, time.time())
                request_count[request] = data

            data = request_count.get(request)
            time_dif = time.time() - data.updated_time
            fill_amount = time_dif * self.token_rate
            bucket = data.bucket
            data.bucket = min(self.limit, bucket + fill_amount)
            data.updated_time = time.time()
            data.bucket -= 1
            if data.bucket > 1:
                return True
            return False
        except TokenBucketException as e:
            raise f"Fail to execute - {str(e)}"
