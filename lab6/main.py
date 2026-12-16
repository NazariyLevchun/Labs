import random
from decorators import even_check


@even_check
def get_random_number():
    return random.randint(1, 100)


if __name__ == "__main__":
    num = get_random_number()
    print(f"Повернуте число: {num}")