class CarteiraDigital: 
    def __init__(self,titular, saldo):
        self.titular = titular
        self.saldo = saldo
        
    def adcionar_saldo(self, valor): 
        if valor > 0:
            self.saldo += valor
            print("Saldo adcionado!")
        else: 
            print("Digite um valor válido!")
    
    def realizar_pagamento(self, valor): 
        if valor > 0 and valor <= self.saldo: 
            self.saldo -= valor
            print("Pagamento Realizado!")
        else: 
            print("Pagamento Invalido")
    
    def consultar_saldo(self):
        print("=======")
        print(f"Titular: {self.titular}")
        print(f"Saldo: {self.saldo}")
        print("=======")
        
        
