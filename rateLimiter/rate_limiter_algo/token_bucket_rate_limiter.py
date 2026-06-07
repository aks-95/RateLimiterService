import time

from rateLimiter.config import RateLimiterConfig
from rateLimiter.rate_limiter_algo._base_limiter import RateLimiter


class TokenBucketRateLimiter(RateLimiter):
    def __init__(self,refill_rate,capacity, config : RateLimiterConfig = None):
        if config is not None:
            self.refill_rate = config.refill_rate
            self.capacity = config.capacity
        else :
            self.refill_rate = refill_rate
            self.capacity = capacity
        self.request = {}
    def is_request_allowed(self,key):
        now = time.monotonic()
        if key not in self.request:
            self.request[key] = {"last_refill_time" : now, "current_tokens" : self.capacity}
        req = self.request[key]
        new_token =  req['current_tokens'] + (now - req["last_refill_time"]) * self.refill_rate
        req['current_tokens'] = min(new_token,self.capacity)
        req["last_refill_time"] = now
        print(f'available tokens: {req["current_tokens"]}')
        if req['current_tokens'] < 1:
            return False
        req['current_tokens'] -= 1
        return True