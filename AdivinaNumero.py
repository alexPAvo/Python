import random

NumSecreto = random.randint(1,100)
NumUsuario = int(input("Ingresa un numero de entre del 1 al 100 ...\n"))
Contador = 1

while True:
    if NumUsuario == NumSecreto:
        print("Acertaste el numero es: ", NumSecreto)
        print("Tuviste ",Contador," intentos para adivinar el numero.")
        break
    elif NumUsuario > NumSecreto:
        print("El numero que es mas chico.")
    else:
        print("El numero que es mas grande.")
    NumUsuario = int(input("Ingresa un numero de entre del 1 al 100 ...\n"))
    Contador += 1
        