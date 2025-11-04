# Crear una clase que genere los cuadrados de los números del 1 al 10 sin usar iter(), pero proporcionando un método que devuelva la lista completa

class Cuadrados:
    def obtener_cuadrados(self):
        return [numero ** 2 for numero in range(1, 11)]

if __name__ == "__main__":
    cuadrados = Cuadrados()
    print("los cuadrados de los numeros del 1 al 10 son:")
    print(cuadrados.obtener_cuadrados())
    