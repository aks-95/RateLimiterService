from rateLimiter.rate_limiter_algo import leaky_bucket_rate_limiter as tlr, sliding_window_rate_limiter as srl, \
    fixedwindowratelimiter as flr, token_bucket_rate_limiter as tkr


def rateLimtertest():
    rate_limiter = flr.FixedWindowRateLimiter(4, 10)
    client_id = "kxakshay"
    while True:
        key = input("press enter  to check rate limiter, any other key to quit")
        if key == "":
            # output = rate_limiter.is_request_allowed(client_id)
            output = rate_limiter.is_request_allowed_redis(client_id)
            print(f"request is {output}")
        else:
            print(f"typed {key} quitting!!!!")
            break


def rateLimtertestSliding():
    rate_limiter = srl.SlidingWindowRateLimiter(4,10)
    client_id = "kxakshay"
    while True:
        key = input("press enter  to check rate limiter, any other key to quit")
        if key == "":
            output = rate_limiter.is_request_allowed(client_id)
            print(f"request is {output}")
        else:
            print(f"typed {key} quitting!!!!")
            break

def rate_limiter_test_token_bucket():
    rate_limiter = tkr.TokenBucketRateLimiter(refill_rate = 0.5,capacity=10)
    client_id = "kxakshay"
    while True:
        key = input("press enter  to check rate limiter, any other key to quit")
        if key == "":
            output = rate_limiter.is_request_allowed(client_id)
            print(f"request is {output}")
        else:
            print(f"typed {key} quitting!!!!")
            break

def rate_limiter_test_leaky_bucket():
    rate_limiter = tlr.LeakyBucketRateLimiter(0.5,10)
    client_id = "kxakshay"
    while True:
        key = input("press enter  to check rate limiter, any other key to quit")
        if key == "":
            output = rate_limiter.is_request_allowed(client_id)
            print(f"request is {output}")
        else:
            print(f"typed {key} quitting!!!!")
            break
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    # rateLimtertest()
    # rateLimtertestSliding()
    # rate_limiter_test_token_bucket()
    rate_limiter_test_leaky_bucket()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
