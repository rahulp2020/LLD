import math
import time
from abc import ABC, abstractmethod

from EventBus.retry.Exceptions import RetryableException
from EventBus.utils.config import GeneralConfig


class RetryStrategy(ABC):
    @abstractmethod
    def execute(self, func, *args, **kwargs):
        pass


class PeriodicRetry(RetryStrategy):
    def __init__(self):
        self.GeneralConfig = GeneralConfig()
        self.attempts = self.GeneralConfig.max_retry
        self.base_retry_time = self.GeneralConfig.base_retry_time
        self.current_attempt = 0

    def execute(self, func, *args, **kwargs):
        while self.current_attempt < self.attempts:
            try:
                return func(*args, **kwargs)
            except RetryableException as e:
                self.current_attempt += 1
                wait_time = self.base_retry_time
                print(f"[Retry-{self.current_attempt}] Retrying after {wait_time}s due to: {e}")
                time.sleep(wait_time)

        raise RetryableException("Max retry attempts exceeded")


class ExponentialBackoff(RetryStrategy):
    def __init__(self):
        self.GeneralConfig = GeneralConfig()
        self.attempts = self.GeneralConfig.max_retry
        self.base_retry_time = self.GeneralConfig.base_retry_time
        self.current_attempt = 0

    def get_exponential_wait_time(self):
        return math.pow(2, self.current_attempt - 1)

    def execute(self, func, *args, **kwargs):
        if self.current_attempt < self.attempts:
            try:
                return func(*args, **kwargs)
            except RetryableException as e:
                self.current_attempt += 1
                wait_time = self.get_exponential_wait_time()
                time.sleep(wait_time)
                return self.execute(func, *args, **kwargs)
        else:
            raise RetryableException("Max retry attempted and pushed to dead later queue")
