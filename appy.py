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

def cor_mensagem(niveis):
    if niveis == 1:
        return Fore.RED
    elif niveis == 2:
        return Fore.YELLOW
    elif niveis == 3:
        return Fore.GREEN
    elif niveis ==4:
        return Fore.CYAN
    elif niveis ==5:
        return Fore.BLUE
    else:
        return Fore.WHITE
    
for nivel in niveis:
    cor =cor_mensagem(nivel)
    print(cor + f"Nível {nivel}: {mensagens[nivel]}")
    