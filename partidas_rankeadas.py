def receber_derrotas():
    while True:
        try:
            entrada_derrotas = int(input("Digite a quantidade de derrotas do jogador:"))
            return entrada_derrotas
        except ValueError:
            print("Digite somente números")

def receber_vitorias():
    while True:
        try:
            entrada_vitorias = int(input("Digite a quantidade de vitórias do jogador:"))
            return entrada_vitorias
        except ValueError:
            print("Digite somente números")
        
def calcular_saldo_de_vitorias(derrotas, vitorias):
    saldo_rankeada = vitorias - derrotas
    return saldo_rankeada

def verificar_nivel_de_rankeada (saldo_rankeada):
    if saldo_rankeada <= 10:
        return "Ferro"
    
    elif saldo_rankeada <= 20:
        return "Bronze" 
    
    elif saldo_rankeada <= 50:
        return "Prata"  

    elif saldo_rankeada <= 80:
        return "Ouro"  

    elif saldo_rankeada <= 90:
        return "Diamante"

    elif saldo_rankeada <= 100:
        return "Lendário"  
        
    else:
        return "Imortal"        

def main():
    derrotas = receber_derrotas()
    vitorias = receber_vitorias()
    saldo = calcular_saldo_de_vitorias(derrotas, vitorias)
    nivel = verificar_nivel_de_rankeada(saldo)
    
    print(f'O nível de rankeada do jogador é {nivel}')
    
main()