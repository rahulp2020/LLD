
import time
from abc import ABC, abstractmethod


class RetryStrategy(ABC):
    @abstractmethod
    def execute(self, func):
        pass


class RetryableException(Exception):
    pass


class LockException(Exception):
    pass


class ThreadingException(Exception):
    pass


class Retry(RetryStrategy):
    def __init__(self, attempts, wait_time):
        self.attempts = attempts
        self.wait_time = wait_time

    def execute(self, func, *args, **kwargs):
        attempt_count = 0
        while attempt_count < self.attempts:
            try:
                print(f"attempts - {attempt_count}")
                return func(*args, **kwargs)
            except RetryableException as e:
                attempt_count += 1
                time.sleep(self.wait_time)


class LockRetry(RetryStrategy):
    def __init__(self, attempts, wait_time):
        self.attempts = attempts
        self.wait_time = wait_time

    def execute(self, func, *args, **kwargs):
        print("retrying...")
        attempt_count = 0
        while attempt_count < self.attempts:
            try:
                print(f"attempts - {attempt_count}")
                return func(*args, **kwargs)
            except RetryableException as e:
                attempt_count += 1
                time.sleep(self.wait_time)
