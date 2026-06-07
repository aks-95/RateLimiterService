from dataclasses import dataclass
from enum import Enum
class RateLimiterType(Enum):
    FIXED_WINDOW = "fixed_window"
    SLIDING_WINDOW = "sliding_window"
    TOKEN_BUCKET = "token_bucket"
    LEAKY_BUCKET = "leaky_bucket"

@dataclass
class RateLimiterConfig:
    limiter_type: RateLimiterType
    capacity: int
    window_size: int | None = None
    refill_rate: float | None = None
    leak_rate: float | None = None