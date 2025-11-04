# Crear una lista con las primeras letras de las palabras de la lista ["python", "java", Ç++", ruby"].

if __name__ == "__main__":
    palabras = ["python", "java", "c++", "ruby"]
    primeras_letras = [palabra[0] for palabra in palabras]
    print("primeras letras de las palabras:")
    print(primeras_letras)