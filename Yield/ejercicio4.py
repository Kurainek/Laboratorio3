# Crear una función generadora que genere la serie de Fibonacci hasta el décimo elemento usando yield.

def fibonacci(n=10):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

if __name__ == "__main__":
    print("los primeros 10 elementos de la serie de Fibonacci son:")
    for numero in fibonacci():
        print(numero)