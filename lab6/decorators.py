import functools


def even_check(func):
    """Якщо функція повертає парне число, виводить повідомлення."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, int) and result % 2 == 0:
            print("Це парне число!")
        return result
    return wrapper