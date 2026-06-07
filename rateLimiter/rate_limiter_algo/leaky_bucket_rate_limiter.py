import  time

from rateLimiter.config import RateLimiterConfig
from rateLimiter.rate_limiter_algo._base_limiter import RateLimiter


class LeakyBucketRateLimiter(RateLimiter):
    def __init__(self, capacity = None, leaky_bucket_rate = None, config : RateLimiterConfig = None):
        if config is not None:
            self.capacity = config.capacity
            self.leaky_bucket_rate = config.leak_rate
        else:
            self.capacity = capacity
            self.leaky_bucket_rate = leaky_bucket_rate
        self.request = {}
    def is_request_allowed(self, key):
        now = time.monotonic()
        if key not in self.request:
            self.request[key] = {"last_leak_time": now, "current_requests": 0.0}
        req = self.request[key]
        req["current_requests"] -= (now - self.request[key]["last_leak_time"])*self.leaky_bucket_rate
        req["current_requests"] = max(0,req["current_requests"])
        req["last_leak_time"] = now
        print(f"rate limiter {req["current_requests"]}/{self.capacity}")
        if req["current_requests"] >= self.capacity:
            return False
        req["current_requests"] += 1
        return True
