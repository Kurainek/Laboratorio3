# Convertir la lista de grados Celsius [0, 10, 20, 30] a Fahrenheit usando map() y una función lambda.

celsius = [0,10,20,30]
fahrenhit = list(map(lambda x: (x * 9/5)+32, celsius))
print(fahrenhit)