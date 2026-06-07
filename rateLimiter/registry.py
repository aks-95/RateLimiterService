from rateLimiter.rate_limiter_algo._base_limiter import RateLimiter


class RateLimiterRegistry:

    def __init__(self):
        self.limiters = {}

    def register(
        self,
        limiter_name: str,
        limiter: RateLimiter
    ):
        self.limiters[limiter_name] = limiter

    def get(self, limiter_name: str):
        return self.limiters.get(limiter_name)