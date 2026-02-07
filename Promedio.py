Lista = []

while True:
    Calificacion = float(input("Ingresa la calificacion o escribe '-1' cuando termines.\n"))
    if Calificacion == -1:
        break  
    else:
        if Calificacion < 0 or Calificacion > 10:
            print("Ingresa un numero valido. ")
        else:
            Lista.append(Calificacion)

Cantidad = len(Lista)
Suma = 0

for Cuenta in Lista:
    Suma = Suma + Cuenta

if Cantidad > 0:
    Promedio = Suma / Cantidad
    PromRedondo = round(Promedio,2)
    print("El promedio es: ", PromRedondo)
    print("La suma es: ", Suma)
else:
    print("No se ingresaron calificaciones. ")