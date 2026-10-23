class Aluno: 
    def __init__(self,nome, nota1, nota2, nota3):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        
    def calcular_media(self): 
        media = (self.nota1 + self.nota2 + self.nota3) /3
        return media
    
    def Verificar_aprovacao(self):
        media = self.calcular_media()
        if media >= 7 :
            print(f"{self.nome}: Aprovado!")
            
        elif media >= 5:
            print(f"{self.nome}: Recuperação!")
        
        else: 
            print("Reprovado!")
            
aluno1=Aluno("Vinicius", 7,8,9)
aluno1.calcular_media()
aluno1.Verificar_aprovacao()