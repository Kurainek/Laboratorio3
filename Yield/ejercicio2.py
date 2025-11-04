# Crear una función generadora que reciba una lista de números y devuelva solo los números impares usando yield.

def numeros_impares(lista_numeros):
    for numeros in lista_numeros:
        if numeros % 2 != 0:
            yield numeros

if __name__ == "__main__":
    lista = [1,2,3,4,5,6,7,8,9,10]
    print("los numeros imapares son:")
    for impar in numeros_impares(lista):
        print(impar)
        