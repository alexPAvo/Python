class Aventurero:
    def __init__(self, NombreDado, ClaseDada, vidaDada):
        self.nombre=NombreDado
        self.clase=ClaseDada
        self.vida=vidaDada

    def Hacer_daño(self,daño):
        self.vida=self.vida-daño

    def Curarse(self,curar):
        self.vida=self.vida+curar

Heroe1= Aventurero("Gandalf","Mago",100)
Heroe2= Aventurero("Alex", "Guerrero",100)
Heroe3= Aventurero("legolas","arquero",100)

print("Tu nombre es: ",Heroe1.nombre," Su clase es: ",Heroe1.clase)
print("Tu nombre es: ",Heroe2.nombre," Su clase es: ",Heroe2.clase)
print("Tu nombre es: ",Heroe3.nombre," Su clase es: ",Heroe3.clase)

Heroe1.Hacer_daño(30)
print(Heroe1.nombre," a recibido daño: ",Heroe1.vida)
print(Heroe2.nombre," vida ",Heroe2.vida)
print(Heroe3.nombre," vida ",Heroe3.vida)

Heroe1.Curarse(25)
print(Heroe1.nombre," se a curado: ",Heroe1.vida)
print(Heroe2.nombre," vida ",Heroe2.vida)
print(Heroe3.nombre," vida ",Heroe3.vida)
