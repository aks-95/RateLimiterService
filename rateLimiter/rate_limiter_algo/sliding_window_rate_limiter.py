from collections import deque
import  time

from rateLimiter.config import RateLimiterConfig
from rateLimiter.rate_limiter_algo._base_limiter import RateLimiter


class SlidingWindowRateLimiter(RateLimiter):
    def __init__(self, capacity=None, window_size_seconds = None, config: RateLimiterConfig = None):
        if config is not None:
            self.capacity = config.capacity
            self.window_size_seconds = config.window_size
        else:
            self.capacity = capacity
            self.window_size_seconds = window_size_seconds
        self.request = {}

    def is_request_allowed(self, key):
        now = time.monotonic()
        if key not in self.request:
            self.request[key] = deque()
        dq = self.request[key]
        print(f'{len(dq)} / {self.capacity}')
        while dq and  dq[0] <= now-self.window_size_seconds:
            dq.popleft()
        if len(dq) >= self.capacity:
            return False
        dq.append(now)
        return  True