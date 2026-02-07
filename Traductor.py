Lista = {
    "rojo": "red",
    "amarillo": "yellow",
    "gris": "grey",
    "negro": "black",
    "azul": "blue",
    "verde": "green"
}

while True:
    Busqueda = input("Escribe un color o si quieres salir escribe 'salir'\n")
    BusquedaMin = Busqueda.lower()
    if BusquedaMin == 'salir':
        break
    else:
        if BusquedaMin in Lista:
            print("La traduccion del color: ",Busqueda," es ",Lista[BusquedaMin])
        else:
            print("Esa color no esta en la base de datos.")