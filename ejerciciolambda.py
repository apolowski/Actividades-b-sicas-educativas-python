
palabras = ["HOLA", "Mundo", "PYTHON", "Programacion", "EJEMPLO"]
palabras_minusculas = []

for palabra in palabras:
    palabras_minusculas.append(palabra.lower())

print("Lista original:", palabras)
print("Lista en minúsculas:", palabras_minusculas)

print('------------------------------------------------------------------------------------------------------------------------')

numeros = [1, 2, 3, 4, 5, 10]

resultados = []

for numero in numeros:
    resultado = numero * 3
    resultados.append(resultado)

print("Lista original:", numeros)
print("Lista multiplicada por 3:", resultados)