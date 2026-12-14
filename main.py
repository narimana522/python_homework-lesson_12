def commission(func):
    def wrapper(balance, amount):
        amount += 1  

        if balance >= amount:
            return func(balance, amount)
        else:
            return "Mistake: no enough balance"

    return wrapper


@commission
def transaction(balance, amount):
    balance -= amount
    return f"Succes transaction! remaining balance: {balance} GEL"


print(transaction(100, 50))
print(transaction(30, 50))



def count_calls(func):
    count = 0

    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1

        print(f"Function was called {count}-times")

        return func(*args, **kwargs)

    return wrapper


@count_calls
def say_hello():
    print("Hello!")


say_hello()
say_hello()
say_hello()