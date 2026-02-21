def placasUnicas():
    placas = {"ABC123","XYZ999","AAA111","BBB222"}

    placas.add("DDD444")
    placas.remove("BBB222")

    nuevas = {"EEE555", "ABC123"}

    union = placas.union(nuevas)

    diferencia = placas.difference(nuevas)

    print("Placas", placas)
    print("Union", union)
    print("Diferencia", diferencia)
placasUnicas()