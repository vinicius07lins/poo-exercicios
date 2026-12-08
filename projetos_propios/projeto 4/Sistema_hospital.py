from abc import ABC, abstractmethod
class Pessoa(ABC): 
    def __init__(self, nome, idade, cpf):
        self.nome = nome 
        self.idade = idade
        self.cpf = cpf
        
    @abstractmethod
    def mostrar_dados(self):
        pass

class Paciente(Pessoa): 
    def __init__(self, nome, idade, cpf):
        super().__init__(nome, idade, cpf)
        
    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Idade : {self.idade}")
        print(f"Cpf : {self.cpf}")
        
    def Agendar_consulta(self): 
        print(f"Ola, {self.nome}!, Sua consulta foi Agendada")
        
class Medico(Pessoa): 
    def __init__(self, nome, idade, cpf,especialidade, crm):
        super().__init__(nome, idade, cpf)
        
        self. especialidade = especialidade
        self.crm = crm
        
            
    def mostrar_dados(self):
        print(f"Nome : {self.nome}")
        print(f"idade : {self.idade}")
        print(f"Especialidade: {self.especialidade}")
        print(f"CRM : {self.crm}")

class Clinica: 
    def __init__(self):
        self.pacientes = []
        self.medicos = []
        
    def adicionar_paciente(self,paciente): 
        self.pacientes.append(paciente)
        print("Paciente adcionado!⚖️")
        
    def adcionar_medico(self, medico): 
        self.medicos.append(medico)
        print("Medico adcionado!✔️")
        
    def listar_pessoas(self): 
        
        for c in self.pacientes: 
            c.mostrar_dados()
                                    # TIVE UMA PEQUENA DIFICULDADE NA FUNÇÃO 'listar_pessoas: '
        for c in self.medicos: 
            c.mostrar_dados() 
            
    
            

# => Momento teste

clinica = Clinica()

paciente1 = Paciente("Vinicius", 19, "11345445")
paciente2 = Paciente("Carlos", 35, "123456789")

medico1 = Medico("Paulo", 23, "56789", "Cardiologia", "CRM23434")
medico2 = Medico("Jao", 49,12345, "Pediatria", "CRM90987")

clinica.adicionar_paciente(paciente1)
clinica.adicionar_paciente(paciente2)

clinica.adcionar_medico(medico1)
clinica.adcionar_medico(medico2)


clinica.listar_pessoas()      