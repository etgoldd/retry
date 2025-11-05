from typing import Callable, Any


def retry(func: Callable) -> Callable:
    def inner(*args: list, **kwargs: dict) -> Any:
        ret = func(*args, **kwargs)
        if ret is not None:
            return ret
        return func(*args, **kwargs)
    return inner
