# Crear una función lambda que reciba una cadena y devuelva su longitud.

longitud = lambda cadena: len(cadena)

if __name__ == "__main__":
    cadena = "hola, mundo"
    print(f"la longitud de la '{cadena}' es:", longitud(cadena))

