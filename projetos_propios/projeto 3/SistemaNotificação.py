from abc import ABC, abstractmethod
from rich import print
class Notificacao(ABC): 
    def __init__(self, destinario, mensagem):
        self.destinario = destinario
        self.mensagem = mensagem
        
    @abstractmethod
    def enviar(self): 
        pass

class Email(Notificacao): 
    def __init__(self, destinario, mensagem):
        super().__init__(destinario, mensagem)
        
    def enviar(self):
        print(f"{self.destinario}|{self.mensagem}")
        print("[red]Seu email foi enviando com sucesso![/red]")
        
class SMS(Notificacao): 
    def __init__(self, destinario, mensagem):
        super().__init__(destinario, mensagem)
        
    def enviar(self):
        print(f"{self.destinario}|{self.mensagem}")
        print("[blue]Seu sms foi enviado com sucesso![/blue]")
        
class WhatsApp(Notificacao): 
    def __init__(self, destinario, mensagem, audio):
        super().__init__(destinario, mensagem)
        
        self.audio = audio
        
    def enviar(self):
        print(f"{self.destinario}|{self.mensagem}")
        print("[green]Sua mensagem pelo WhatsApp foi enviada com sucesso![/green]")
        
    def enviar_audio(self): 
        print(f"{self.audio}.....")
        print("[green]Seu audio foi enviado![/green]")
        

email = Email("Joana", "Ola Joana, voce esta preparada para a sua entrevista de emprego? ")
email.enviar()

sms = SMS("kaue", "VAMO NO JIUUUUUUUU???")
sms.enviar()

whatsaap = WhatsApp("Mestre", "to ino no treino mestraooo!", "Testando audio!")
whatsaap.enviar()
whatsaap.enviar_audio()

lista = [email,sms,whatsaap]
for c in lista: 
    print(lista)