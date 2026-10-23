
class Funcionario: 
    def __init__(self, nome = str, salario = int):
        self.nome = nome
        self.salario = salario
        
    
        
    def mostrar_dados(self):
        print(f"""
              Nome : {self.nome}
              Salario : R$ {self.salario}
              """)
    
        
class Gerente(Funcionario): 
    def __init__(self, nome, salario):
        super().__init__(nome, salario)
    
    def mostrar_dados(self):
        print(f"""
              Nome : {self.nome}
              Salario : {self.salario}
              """)
    
    def receber_bonus(self,valor): 
        self.salario += valor
        print(f"{self.nome}, ganhou {valor}% de bonus")
    
class Desenvolverdor(Funcionario): 
    def __init__(self, nome, salario, linguagem):
         super().__init__(nome, salario)
         
         self.linguagem = linguagem
         
    def mostrar_dados(self):
        print(f"""
              Nome : {self.nome}
              Salario : {self.salario} 
              
              """)
    
    def apresentaçao_dev(self): 
        print(f"{self.nome} Trabalha com {self.linguagem}")
        