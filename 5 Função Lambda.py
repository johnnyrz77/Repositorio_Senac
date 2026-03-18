numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

quadrados = list(filter(lambda x: (x ** 0.5).is_integer(), numeros))

print(quadrados)