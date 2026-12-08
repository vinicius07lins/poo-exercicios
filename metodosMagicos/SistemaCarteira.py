class Carteira: 
    def __init__(self, saldo):
    
        self.saldo = saldo
        
    def __str__(self):
        print(f" tem {self.saldo} em sua carteira")
        
    def __eq__(self, outro):
        if self.saldo == outro.saldo: 
            return True
        
        else: 
            return False
        
    def __ne__(self, outro):
        if self.saldo != outro: 
            return True
        
        else: 
            return False




