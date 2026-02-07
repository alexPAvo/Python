class Banco:
    def __init__(self,NombreReci,SaldoReci):
        self.nombre=NombreReci
        self.saldo=SaldoReci

    def Depositar(self,DepositoReci):
        self.saldo= self.saldo+DepositoReci

    def Retiros(self,RetiroReci):
        if RetiroReci <= self.saldo:
            self.saldo= self.saldo-RetiroReci
        else:
            print("Fondos insuficientes para realizar el retiro.")

Cuenta1= Banco("Ana",500)
Cuenta2= Banco("Beto",100)

print(Cuenta1.nombre," tiene ",Cuenta1.saldo," pesos")
print(Cuenta2.nombre," tiene ",Cuenta2.saldo," pesos")

Cuenta1.Retiros(200)
print(Cuenta1.nombre, "ahora tiene", Cuenta1.saldo, "pesos")

Cuenta2.Retiros(500)
print(Cuenta2.nombre, "ahora tiene", Cuenta2.saldo, "pesos")
