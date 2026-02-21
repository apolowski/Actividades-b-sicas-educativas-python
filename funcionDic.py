def clienteInfo():
    cliente = {
        "nombre":"Edward",
        "Vehiculos":"abc123",
        "horas":3
    }    
    cliente["pago"] = 1500
    
    cliente.update({"horas":4})

    nombre = cliente.get("nombre")

    valores = cliente.values()
    cliente.pop("Vehiculos")
    print("cliente", cliente)
    print("nombre:", nombre)
    print("Valores", valores)
clienteInfo()