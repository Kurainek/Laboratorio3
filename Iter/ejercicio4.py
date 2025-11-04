# Crear un iterador que recorra los elementos de una lista de cadenas y devuelva cada cadena en mayúsculas.

class mayúsculas:
    def __init__(self, lista):
        self.lista = lista
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.lista):
            resultado = self.lista[self.index].upper()
            self.index += 1
            return resultado
        else:
            raise StopIteration

if __name__ == "__main__":
    cadenas = ["hola", "mundo", "esto", "es", "un", "iterador"]
    print("cadenas en mayusculas:")
    for palabra in mayusculas(cadenas):
        print(palabra)    