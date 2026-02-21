def datos_prqu():
    info = ("parqueadero central", "cali", 50)
    nombre = info[0]
    ciudad = info[1]

    veces = info.count("cali")

    ##Indice 

    posicion = info.index(50)

    print("Nombre", nombre)
    print("Veces cali", veces)
    print("Posicion",posicion)
    print("Ciudad",ciudad)

datos_prqu()