from decorators import call_twice

counter = 0


@call_twice
def increment():
    global counter
    counter += 1
    print(f"Виклик функції, counter = {counter}")
    return counter


@call_twice
def greet(name):
    print(f"Привіт, {name}!")
    return f"Привіт, {name}!"