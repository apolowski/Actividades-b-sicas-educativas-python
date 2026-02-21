"""

x = 10 

print(type(x))

a=5 

b=3.5

c='python'

d=True


print(type(a))
print(type(b))
print(type(c))
print(type(d))

dato = input('Ingrese algo')
print('El tipo de dato es', type(dato))

num = 10

if type(num) == int:
    print('Es un entero')
else:
    print('No es entero')
"""
"""
def saludo():
    print('Hola mundo')

saludo()

def saludar(nombre):
    print('Holaa',nombre)

saludar('Andres')

def suma (a,b):
    return(a+b)
resultado  = suma(8,3)
print(resultado)

def resta (a,b):
    resultadores = a-b 
    print(resultadores)

resta(4,2)

def dividir (a, b):
    if b == 0:
        return "No se puede dividir entre cero"
    return a/b
print(dividir(0,0))
"""
"""

def sumaLista(lista):

    total=0

    for numero in lista:
        total += numero
    return total

numeros = [1,2,3,4,5]

print(sumaLista(numeros))

def mayor (lista):
    maximo=lista[0]
    for n in lista:
        if n > maximo:
            maximo = n
    return maximo
print(mayor([3,4,7,9,2,]))
"""
def encontrarMayor():
    mayor = None
    while True:
        entrada = input("Escribe un número (0 para terminar): ")
        t = entrada.strip()
        if t.startswith("-"):
            t2 = t[1:]
        else:
            t2 = t
        if not (t2.isdigit() and t2 != ""):
            print("dato inválido")
            continue
        x = int(entrada)
        if x == 0:
            break
        if mayor is None or x > mayor:
            mayor = x
    if mayor is None:
        print("No hay números")
        return None
    print("El mayor es:", mayor)
    return mayor
encontrarMayor()

