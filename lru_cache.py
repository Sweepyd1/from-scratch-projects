from typing import Callable
from collections import OrderedDict

def lru_cache(maxsize: int):
    def wrapper(func: Callable):
        cache = OrderedDict()
        def inner(*args, **kwargs):
            key = args
            if key in cache:
                return cache[key]
            
            result = func(*args, **kwargs)
            cache[key] = result
            cache.move_to_end(key=key)
            
            if len(cache) > maxsize:
                cache.popitem(last=False)
            return result

        return inner

    return wrapper

@lru_cache(maxsize=128)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(100))
