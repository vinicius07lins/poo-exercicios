class Pessoa: 
    def __init__(self,nome, idade, profissao):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao
        
    def apresentar(self): 
        print(f"Me chamo {self.nome}, tenho {self.idade} e trabalho com {self.profissao}")
        
    def fazer_aniversario(self): 
        self.idade +=1
        print(f"Parabens {self.nome} você fez {self.idade} anos!")
        
