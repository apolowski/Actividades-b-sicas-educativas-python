"""
def correcto():
    print('Respuesta correcta')

def xd():
    print('are you gayy?')

print('Elige una entre 2 opciones')
print('Solo escribe 1 o 2')

prim = input('(1)Bocca o (2)River?')
if prim == "1":
    correcto()
elif prim == "2":
    xd()

sec = input('(1)Malphite o (2)Darius?')
if sec == "1":
    correcto()
elif sec == "2":
    xd()

ter = input('(1)Malzahar o (2)Katarina?')
if ter=="1":
    xd()

elif ter=="2":
    correcto()



def saludo(nombre):
    print('Hola',nombre)

saludo("Andres")
saludo("Luis")




def mostrarEdad(edad):
    print("Usted tiene" , edad, "años")

edad = input("Cuantos años tienes?")

mostrarEdad(edad)

def sumar (a, b):
    return a + b

resltado =  sumar (5, 5)
print (resltado)

def multi (a, b):
    return a * b

resltados =  multi (5, 5)
print (resltados)

numero = []
for i in range (5):
    numero.append(i)

print(numero)

numero = [i for i in range(5)]
print(numero)



try:
    numero =int (input("ingrese un numero entero"))
    print(10/numero)

except:
    print('Te dije un numero entero pedazo de mierda')
"""

try:
    numero = float (input("Ingrese su edad"))
    if numero >= 18 :
        print('vaya buscando camello')
    else:
        print('Menorsito')
except:
    print('Portate serio carechimba')
