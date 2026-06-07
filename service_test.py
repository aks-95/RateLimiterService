from rateLimiter.config import RateLimiterType, RateLimiterConfig
from rateLimiter.factory import RateLimiterFactory
from rateLimiter.rate_limiter_algo.fixedwindowratelimiter import FixedWindowRateLimiter
from rateLimiter.rate_limiter_algo.leaky_bucket_rate_limiter import LeakyBucketRateLimiter
from rateLimiter.rate_limiter_algo.sliding_window_rate_limiter import SlidingWindowRateLimiter
from rateLimiter.rate_limiter_algo.token_bucket_rate_limiter import TokenBucketRateLimiter
from rateLimiter.service import RateLimiterService

factory = RateLimiterFactory()
factory.register(RateLimiterType.FIXED_WINDOW,
                 lambda  config : FixedWindowRateLimiter(
                     config.capacity,
                     config.window_size
                 ))

factory.register(RateLimiterType.SLIDING_WINDOW,
                 lambda  config : SlidingWindowRateLimiter(
                     config.capacity,
                     config.window_size
                 ))

factory.register(RateLimiterType.TOKEN_BUCKET,
                 lambda  config : TokenBucketRateLimiter(
                     config.refill_rate,
                     config.window_size
                 ))
factory.register(RateLimiterType.LEAKY_BUCKET,
                 lambda  config : LeakyBucketRateLimiter(
                     config.leak_rate,
                     config.window_size
                 ))



service = RateLimiterService()

service.register_limiter(
    "login-api",
    RateLimiterConfig(
        limiter_type=RateLimiterType.FIXED_WINDOW,
        capacity=5,
        window_size=60
    )
)

# service.register_limiter(
#     "payment-api",
#     RateLimiterConfig(
#         limiter_type=RateLimiterType.TOKEN_BUCKET,
#         capacity=10,
#         refill_rate=2
#     )
# )

allowed = service.allow_request(
    "login-api",
    "user123"
)

print(allowed)