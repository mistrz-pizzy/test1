def closure(n):
    def inner():
        nonlocal n
        n += 1
        return n

    return inner


a = closure(15)
print(a())
print(a())
print(a())
print(a())