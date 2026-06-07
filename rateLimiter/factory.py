class RateLimiterFactory:

    _registry = {}

    @classmethod
    def register(cls, limiter_type, creator):
        cls._registry[limiter_type] = creator

    @classmethod
    def create(cls, config):
        return cls._registry[config.limiter_type](config)


