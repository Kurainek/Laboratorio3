# Concatenar todas las cadenas de la lista ["Hola", , "Mundo", ¡"] usando reduce().

from functools import reduce

cadenas = ["hola", " ", "mundo", "!"]
resultado = reduce(lambda x, y: x + y, cadenas)
print(resultado)