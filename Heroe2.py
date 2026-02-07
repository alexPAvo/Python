class Heroe:
    def __init__(self,NombreRec,SaludRec):
        self.nombre=NombreRec
        self.salud=SaludRec
    
    def RecibirDaño(self,daño):
        self.salud= self.salud-daño

    def Curarse(self,curar):
        self.salud= self.salud+curar

NombreRec= input("Ingresa tu nombre: ")
Jugador1= Heroe(NombreRec,100)

print("Tu nombre es: ",Jugador1.nombre,"\nTu vida es: ",Jugador1.salud)
Jugador1.RecibirDaño(30)
print("Recibiste daño: ",Jugador1.salud)
Jugador1.Curarse(20)
print("Te curaste: ",Jugador1.salud)        