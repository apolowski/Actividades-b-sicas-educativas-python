def gestionar_vehiculos():
    vehiculos = ["abc123","xyz999","AAA111"]

    vehiculos.append("BBB222")
    
    vehiculos.insert(1, "CCC333")

    vehiculos.remove("AAA111")

    eliminado = vehiculos.pop()
    
    vehiculos.sort()

    vehiculos.reverse()

    cantidad = vehiculos.count("abc123")

    copia = vehiculos.copy()

    print("Lista final", vehiculos)
    print("Eliminar", eliminado)
gestionar_vehiculos()