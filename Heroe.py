class Heroe:
    def __init__(self,NombreRec,SaludRec):
        self.nombre=NombreRec
        self.salud=SaludRec

NombreRec= input("Ingresa tu nombre: ")

Jugador1= Heroe(NombreRec,100)

print("Tu nombre es: ",Jugador1.nombre,"\nTu vida es: ",Jugador1.salud)
        