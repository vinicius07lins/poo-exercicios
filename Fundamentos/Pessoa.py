class Pessoa: 
    def __init__(self, nome, idade, cidade):
        self.nome = nome
        self.idade = idade
        self.cidade = cidade
        
    def apresentacao(self):
        print(f'Olá {self.nome}, voce mora em {self.cidade} e tem {self.idade}')
    
    def aniversario(self):
        self.idade += 1
        print(f"PARABENS ,{self.nome}! voce fez {self.idade} anos ")
        
