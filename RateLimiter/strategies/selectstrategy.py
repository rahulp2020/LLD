from RateLimiter.enum.strategyenum import Strategy
from RateLimiter.strategies.limitstrategy import TokenBucket


class SelectStrategy:
    @classmethod
    def run(cls, strategy: Strategy):
        if strategy == strategy.SLIDING_WINDOW:
            return TokenBucket()
        elif strategy == strategy.TOKEN_BUCKET:
            return TokenBucket()
        elif strategy == strategy.FIXED_WINDOW:
            return TokenBucket()
        else:
            raise ValueError("Unsupported strategy")


