# Crear una lista con los cuadrados de todos los números pares del 1 al 20.

if __name__ =="__main__":
    cuadrados_pares = [numero**2 for numero in range(1,21) if numero % 2 == 0]
    print("cuadrados de numeros pares del 1 al 20:")
    print(cuadrados_pares)
    