# Filtrar las palabras que empiezan con “p” de la lista ["perro","gato","pato","hamster"].

palabras = ["perro","gato","pato","hamster"]
palabras_con_p = list(filter(lambda x: x.startswith('p'), palabras))
print(palabras_con_p)