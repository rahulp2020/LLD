import time

from RateLimiter.model.request import Request


class RateLimiter:
    def __init__(self, strategy):
        self.request_count = dict()
        self.strategy = strategy

    def allow_request(self, request: Request):
        request.requested_time = time.time()
        return self.strategy.execute(request, self.request_count)
