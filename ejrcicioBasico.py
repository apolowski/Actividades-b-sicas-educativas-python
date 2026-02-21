nombre=input("Ingrese su nombre")
edad=input("Ingrese su edad")
estatura=input("Ingrese su estatura")
est=True
res=input("Es un estudiante?")
print("Hola ",nombre," de ",edad," años, quien diria que mides ", estatura, "m")
print(f"¿Estuadiante?:{est}")
if res=="si":
    est=True
elif res=="no":
    est=False
else:
    est=False
    print("Coja oficio")
    


