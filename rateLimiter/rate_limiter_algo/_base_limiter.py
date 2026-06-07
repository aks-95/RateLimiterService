from abc import ABC, abstractmethod
class RateLimiter(ABC):
    @abstractmethod
    def is_request_allowed(self, key : str)->bool:
        pass


