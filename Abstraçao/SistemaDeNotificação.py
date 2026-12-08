from abc import ABC, abstractmethod
from rich import inspect, print
class Notificador(ABC): 
    @abstractmethod
    def enviar(self, mensagem, destinario):
        pass
    
class NotificadorEmail(Notificador): 
    def enviar(self, mensagem, destinario):
        print(f"[EMAIL] Enviando para {destinario}: {mensagem}")
    
class NotificadorSMS(Notificador): 
    def enviar(self, mensagem, destinario):
        if len(mensagem) > 160: 
            mensagem = mensagem[:157] + ". . . "
        print(f"[SMS] Enviando para {destinario}: {mensagem}")
        
