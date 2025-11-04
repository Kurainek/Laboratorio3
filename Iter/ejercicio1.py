# Crear un contador del 10 al 15 usando iter() y recorrerlo con next().

def contador():
    cont = iter(range(10,16))
    try:
        while True:
            print(next(cont))
    except StopIteration:
        print("conteo finalizado.")

if __name__ == "__main__":
    contador()