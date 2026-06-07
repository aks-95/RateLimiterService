import time
import  redis

from rateLimiter.config import RateLimiterConfig
from rateLimiter.rate_limiter_algo._base_limiter import RateLimiter

r  = redis.Redis(host='localhost', port=6379, decode_responses=True)

class FixedWindowRateLimiter(RateLimiter):
    def __init__(self, capacity = None, window_size_seconds = None, config : RateLimiterConfig = None):
        if config is not None:
            self.capacity = config.capacity
            self.window_size_seconds = config.window_size
        else:
            self.capacity = capacity
            self.window_size_seconds = window_size_seconds    
        self.map = {}
    def is_request_allowed(self, key : str)->bool:
        current_time = time.monotonic()
        if key not in self.map:
            self.map[key] = {'count' : 0, 'current_time' : current_time}
        window = self.map[key]
        print(current_time - window['current_time'], self.window_size_seconds)
        if current_time - window['current_time'] >= self.window_size_seconds:
            window['count'] = 0
            window['current_time'] = current_time

        if window['count'] < self.capacity:
             window['count'] += 1
             return True
        return False

    def is_request_allowed_redis(self, key : str)->bool:
        current_time = time.monotonic()
        window_id = current_time//self.window_size_seconds
        key = f"rate_limiter:{key}-{window_id}"
        count = r.incr(key)
        if count == 1:
            r.expire(key, self.window_size_seconds)
        print(f"{key} : {count}")
        return self.capacity >= count




