import time

cache = {}

def get_from_cache(kay):
    if kay in cache:
        value, timestamp = cache[kay]
        if time.time() - timestamp < 1800:
            return value
    return None

def set_cache(kay, value):
    cache[kay] = (value, time.time())
