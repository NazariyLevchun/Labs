from functools import wraps


def call_twice(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)              # перший виклик, результат відкидаємо
        result = func(*args, **kwargs)     # другий виклик
        return result                      # повертаємо лише другий результат
    return wrapper