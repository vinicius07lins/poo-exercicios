from abc import ABC,abstractmethod
from rich import inspect, print

class Pessoa (ABC): 
    def __init__(self, nome, salario, id):
        self.nome = nome 
        self.salario = salario
        self.id = id
        
    def __str__(self):
        return f"Nome : {self.nome} | Salario : {self.salario} | id : {self.id}"
    
    @abstractmethod
    def adcionar_bonus(self, valor): 
        pass
    
    @abstractmethod
    def mostrar_dados(self): 
        pass
    
    def __eq__(self, outra):
        if isinstance(outra, Pessoa): 
            return self.id == outra.id
        return False
        
        
        
        
        
class Gerente (Pessoa): 
    def __init__(self, nome, salario, id, cargo):
        super().__init__(nome, salario, id)  
        self.cargo = cargo      
        
        
    def adcionar_bonus(self, valor): 
        if valor > 0: 
            self.salario += valor
        
   
        
    def mostrar_dados(self): 
        print(f"""[yellow]
                nome : {self.nome}
                salario : {self.salario}
                cargo : {self.cargo}
                id : {self.id}
                [/yellow]
              """)
        
        
class Funcionario (Gerente): 
    def __init__(self, nome, salario, id, cargo):
        super().__init__(nome, salario, id, cargo)
        
   
            
    def adcionar_bonus(self, valor): 
            if valor <= 100: 
                self.salario += valor
                print(f"{self.nome}, Recebeu R${valor:.2f} de bonus!")
            else:
                print("[red]Voce nao pode adcionar esta quantidade de bonus[/red]")

    def mostrar_dados(self): 
        print(f""" [blue]
                nome : {self.nome}
                salario : R${self.salario:.2f}
                cargo : {self.cargo}
                id : {self.id}
                [/blue]
                """)
        
class Suporte(Gerente): 
    def __init__(self, nome, salario, id, cargo, dispositivo_movel):
        super().__init__(nome, salario, id, cargo)
        self.dispositivo = dispositivo_movel
        
    def adcionar_bonus(self, valor): 
            if valor >0:
                self.salario += valor 
                print(f"{self.nome}, Recebeu R${self.salario:.2f} de bonus!") 

    def mostrar_dados(self): 
        print(f"""[white][underline]
        Nome : {self.nome}
        Salario : R${self.salario:.2f}
        Cargo : {self.cargo}
        id : {self.id}
        [italic] Dispositivo usado: {self.dispositivo}[/italic]
        [/underline]
        [/white]
        """)
        
# ======================== MOMENTO DE TESTE ================================== 
print("===== Gerentes =====")
gerente1 = Gerente (nome= "vinicius", salario=1500, id= "#2309", cargo="Carregado da equipe de TI")
gerente1.mostrar_dados()

print("===== Gerentes pós o bonus ======")
gerente1.adcionar_bonus(400)
gerente1.mostrar_dados()

print("===== Funcionarios ====")
Funcionario1 = Funcionario(nome= "Gustavo Guanabara", salario= 1200, id= "#2980", cargo= "Limpador de peças de computador" )
Funcionario1.mostrar_dados()
print("==== Funcionarios pós o bonus ====")
Funcionario1.adcionar_bonus(1000)
Funcionario1.mostrar_dados()

print("==== suporte ====")
suporte1 = Suporte(nome= "otavio", salario= 1500, id="#345", cargo= "Suporte de analista de dados,", dispositivo_movel="notebook ASUS")
suporte1.mostrar_dados()
print("==== suporte pós o bonus ====")
suporte1.adcionar_bonus(90)
suporte1.mostrar_dados()

print("===== teste para ver se os id é iguais")

Funcionario2 = Funcionario(nome= "Gustavo Guanabara", salario= 1200, id= "#800", cargo= "Limpador de peças de computador" )
Funcionario3 = Funcionario(nome= "Gustavo Guanabara", salario= 1200, id= "#800", cargo= "Limpador de peças de computador" )
print(Funcionario2 == Funcionario3 )
if Funcionario3 == Funcionario2: 
    print("id sao iguais")
    
else: 
    False
