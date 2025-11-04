# Crear una clase con un método __iter__() que use yield para generar los cuadrados de los números del 1 al 10.

class Cuadrados:
    def __iter__(self):
        for numero in range(1,11):
            yield numero ** 2

if __name__ == "__main__":
    print("los cuadrados de los numeros del 1 al 10 son:")
    for cuadrado in Cuadrados():
        print(cuadrado)
        