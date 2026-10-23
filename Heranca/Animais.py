
from abc import ABC, abstractmethod
class Animais(ABC): 
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        
    @abstractmethod    
    def emitir_sons(self):
        pass
        
class Gato(Animais): 
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
    
    def emitir_sons(self):
        print(f"{self.nome} tem {self.idade}aninhos e está falando 'miauuuuuuuu'")
        
class Cachorro(Animais): 
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        
    def emitir_sons(self):
        print(f"{self.nome} tem {self.idade}aninhos e está falando 'au au au au au au au'")
        
class Peixe(Animais): 
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        
    def emitir_sons(self):
        print(f"{self.nome} tem {self.idade} aninhos e está falando 'blub, blub, blub'")
        
g1 = Gato("Kenguinha", 3)
g1.emitir_sons()

c1 = Cachorro("Totó", 5)
c1.emitir_sons()

p1 = Peixe("Peixonauta", 1)
p1.emitir_sons()