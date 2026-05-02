from colorama import Fore, Style
import random

niveis = [1, 2, 3, 4, 5]

mensagens = {
    1: "Muito Baixo (Crítico)",
    2: "Baixo",
    3: "Médio",
    4: "Alto",
    5: "Muito alto (Alerta!)"
}

def cor_mensagem(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel ==4:
        return Fore.CYAN
    elif nivel ==5:
        return Fore.BLUE
    else:
        return Fore.WHITE
    
def mensagem(nivel):
    if nivel == 1:
        print(cor_mensagem + f"Nível {niveis}: {mensagens[niveis]}")
    elif nivel == 2:
        print(cor_mensagem + f"Nível {niveis}: {mensagens[niveis]}")
    elif nivel == 3:
        print(cor_mensagem + f"Nível {niveis}: {mensagens[niveis]}")
    elif nivel == 4:
        print(cor_mensagem + f"Nível {niveis}: {mensagens[niveis]}")
    elif nivel == 5:
        print(cor_mensagem + f"Nível {niveis}: {mensagens[niveis]}")
    else:
        print(cor_mensagem + f"Nível {niveis}: Não encontrado!")
    
nivel = random.choice(niveis)
cor_mensagem
print(mensagem)
print(Style.RESET_ALL)