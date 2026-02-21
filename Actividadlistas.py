## 1)Guarda 5 números en una lista y muéstralos
print("--------------------------------------------------Guarda 5 números en una lista y muéstralos-------------------------------------------------")
lista = [1,2,3,4,5]
print(lista)

## 2)Agrega un número nuevo a la lista
print("---------------------------------------------------Agrega un número nuevo a la lista--------------------------------------------------------")
lista +=[6]
print(lista)

## 3)Cambia un número de la lista
print("-----------------------------------------------------Cambia un número de la lista------------------------------------------------------------")
lista[0] = 7
print(lista)

## 4)Recorre la lista con un ciclo
print("-------------------------------------------------------Recorre la lista con un ciclo---------------------------------------------------------")
for i in lista:
    print(i)

## 6)Guarda coordenadas en una tupla
print("-------------------------------------------------------Guarda coordenadas en una tupla-------------------------------------------------------")
tupla = (1.3245, 5.3576)
print(type(tupla))

## 7)Accede a un valor de la tupla
print("--------------------------------------------------------Accede a un valor de la tupla--------------------------------------------------------")
print(tupla[0])

## 8)Recorre la tupla con un ciclo
print("-------------------------------------------------------Recorre la tupla con un ciclo----------------------------------------------------------")
for i in tupla:
    print(i)

## 9)Crea un diccionario con datos personales
print("--------------------------------------------------------Crea un diccionario con datos personales-----------------------------------------------")
dic = {
    "Nombre": "Edward",
    "Edad": 23,
    "Telefono": 1234567890
}
print(dic)

## 10)Accede a un dato por su clave 
print("----------------------------------------------------------Accede a un dato por su clave -----------------------------------------------------")
print(dic ["Nombre"])

## 11)Modifica un valor
print("----------------------------------------------------------------Modifica un valor-------------------------------------------------")
dic["Nombre"] = "Andres"
print (dic ["Nombre"])

## 12)Agrega un nuevo dato
print("-------------------------------------------------------------Agrega un nuevo dato----------------------------------------------------")
dic ["documento"] = 1114812058
print("documento:",dic["documento"])

## 13)Crea un conjunto de ropa
print("-------------------------------------------------------------Crea un conjunto de ropa----------------------------------------------------")
ropa = ["pantalon", "pantalon", "camisa", "medias"]
print(ropa)

## 14)Agrega un nueva prenda
print("------------------------------------------------------------------Agrega un nueva prenda-----------------------------------------------")
agregado = input("Aade un nuevo item")
ropa+=[agregado]
print(ropa)

## 15)Elimina valores repetidos
print("---------------------------------------------------------------Elimina valores repetidos--------------------------------------------------")
sett = set (ropa)
print(sett)

