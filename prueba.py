xTrue = True

while xTrue:  

    edad = int(input(''))
    estado = False
    if edad != 0:

        if edad >= 18:
            if estado:
                print('No apto')
            else:
                print('apto')   
    else:
        break