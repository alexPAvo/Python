Lista = []

while True:
    Producto = input("Ingresa el nombre de un producto...\n o escribe 'fin' para salir. \n")
    if Producto == 'fin':
        break
    else:
        Lista.append(Producto)

Cantidad = len(Lista)
print("Cantidad de productos: ",Cantidad)

for cosa in Lista:
    print(cosa)
