# Crear una función generadora que genere la serie de Fibonacci hasta el décimo elemento usando yield.

def fibonacci(n=10):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b