from rateLimiter.config import RateLimiterConfig
from rateLimiter.factory import RateLimiterFactory
from rateLimiter.registry import RateLimiterRegistry


class RateLimiterService:
    def __init__(self):
        self.registry = RateLimiterRegistry()
    def register_limiter(self,limiter_name: str,config: RateLimiterConfig ):
        limiter = RateLimiterFactory.create(config)
        self.registry.register( limiter_name,limiter)
    def allow_request(
        self,
        limiter_name: str,
        key: str
    ) -> bool:

        limiter = self.registry.get(
            limiter_name
        )

        if limiter is None:
            raise ValueError(
                f"{limiter_name} not found"
            )

        return limiter.is_request_allowed(key)