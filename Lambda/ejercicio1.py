# Crear una función lambda que reciba dos números y devuelva el mayor.

maximo = lambda a, b: a if a > b else b

if __name__ == "__main__":
    print("el mayor entre 10 y 20 es:", maximo(10, 20))

    