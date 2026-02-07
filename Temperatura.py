import math

def a_fahre(grado):
    Resultado = grado * 1.8
    Resultado = Resultado + 32
    Resultado = round(Resultado,2)
    return Resultado

def a_cels(grado):
    Resultado = grado - 32
    Resultado = Resultado / 1.8
    Resultado = round(Resultado,2)
    return Resultado

while True:
    Opcion = int(input("Elige un numero \n  1.- Celsius a Fahrenheit\n  2.- Fahrenheit a Celsius\n  3.- Salir\n  "))
    if Opcion == 3:
        break
    elif Opcion == 1:
        grado = float(input("Ingresa el grado Celsius."))
        Resul = a_fahre(grado)
        print("El resultado de Celsius a Fahrenheit es: ", Resul)
    elif Opcion == 2:
        grado = float(input("Ingresa el grado Fahrenheit."))
        Resul = a_cels(grado)
        print("El resultado de Fahrenheit a Celsius es: ", Resul)
    else:
        print("Ingresa un valor valido. ") 
