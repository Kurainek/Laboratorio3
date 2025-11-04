# Crear una lista con los números divisibles por 3 del 1 al 30.

if __name__ == "__main__":
    divisibles_por_3 = [numero for numero in range(1,31) if numero % 3 == 0]
    print("numeros divisibles por 3 del 1 al 30:")
    print(divisibles_por_3)
    