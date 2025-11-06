# iltrar los números mayores a 50 de la lista [10,60,30,80,50,100].

numeros = [10,60,30,80,50,100]
numeros_mayores_50 = list(filter(lambda x: x > 50, numeros))
print(numeros_mayores_50)