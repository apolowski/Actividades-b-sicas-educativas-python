compras = ["arroz","leche","pan"]
print("lista de compras inicial", compras)

compras.append("arepa")
print("lista de compras deespues de agragar arepas:", compras)

compras [0] = "arroz integral"
print("se agrega", compras)

#Tuplas = caja sencilla


coordenadas= (10, 20)

ubicacion= (4.6094, -74.0815)
print("Coordenadas de ubicacion:", ubicacion)

persona = {
    "nombre": "Juan",
    "edad": 30,
    "Ciudad": "Bogotá"
}

print("Informacion de la persona", persona)

print ("Nombre:", persona["nombre"])
print("Edad:", persona["edad"])

persona["profesion"] = "desarrollador"
print(persona)

colores= {"azul","verde"}
print(colores)
colores.add("rojo")
print(colores)
colores.add("rojo")

#list = datos que cambian 
#tuple = datos fijos 
#dict = datos etiquetados 
#set = datos sin duplicados 

numeros = [1,2,2,3,3,4,]
sin_repetidos = set (numeros)
print(sin_repetidos)