Palabra = input("Ingresa una palabra: ")

PalabraMin = Palabra.lower()
PalabraRevez = PalabraMin [::-1]

if PalabraMin == PalabraRevez:
    print("Esto es un palindromo. ")
else:
    print("Esto no es un palindromo. ")