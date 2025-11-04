# Crear una función lambda que reciba una lista y devuelva el primer elemento.

primer_elemento = lambda lista: lista[0] if lista else None 

if __name__ == "__main__":
    lista = [5, 10, 15, 20]
    print("el primer elemento de la lista es:", primer_elemento(lista))
    