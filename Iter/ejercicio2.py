# Crear un generador de números impares del 1 al 20 usando yield en una clase e iterarlo con un for.

class Imapares:
    def __iter__(self):
        for numero in range(1, 21):
            if numero % 2 != 0:
                yield numero

if __name__ == "__main__":
    print("los numeros impares del 1 al 20 son:")
    for impar in Imapares():
        print(impar)