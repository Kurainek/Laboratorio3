# Crear una función generadora que devuelva los primeros 10 números pares usando yield y recorrerla con un for.

def primeros_10_pares():
    for numero in range(20):
        if numero % 2 == 0:
            yield numero

if __name__ == "__main__":
    print("los primeros 10 numeros pares son:")
    for par in primeros_10_pares():
        print(par)

        