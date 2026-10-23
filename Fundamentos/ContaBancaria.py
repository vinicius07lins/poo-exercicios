class Contabancaria: 
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo
        
        
    def depositar(self,valor): 
        self.saldo += valor
        print(f"{self.titular} depositou: {valor}")
        
        
    def sacar(self, valor): 
        if valor <= self.saldo: 
            self.saldo -= valor
            print(f"{self.titular}, sacou: {valor}")
        else: 
            print("Saldo insuficiente!")
            
    def mostrar_dados(self): 
        print(f"Titular: {self.titular}")
        print(f"Saldo: {self.saldo}")
        
