# ==============================
# JOGO SIMPLES DE CARTAS
# ==============================

# Importa o módulo random para sortear cartas
import random


# ----------------------------------------
# 1) CRIAÇÃO DO BARALHO
# ----------------------------------------
# Dicionário onde:
#   chave   -> valor numérico da carta (usado para comparação)
#   valor   -> símbolo que será exibido na tela
baralho = {
    2: '2', 3: '3', 4: '4', 5: '5',
    6: '6', 7: '7', 8: '8', 9: '9',
    10: '10', 11: 'J', 12: 'Q',
    13: 'K', 14: 'A'
}


# ----------------------------------------
# 2) FUNÇÃO PARA SORTEAR 10 CARTAS
# ----------------------------------------
def sortear():
    """
    Sorteia 10 cartas únicas entre 2 e 14.
    random.sample() garante que não haja repetição.
    Retorna uma tupla com os valores numéricos.
    """
    
    # range(2, 15) -> gera números de 2 até 14
    # random.sample(..., 10) -> escolhe 10 números únicos
    cartas_sorteadas = random.sample(range(2, 15), 10)
    
    # Converte para tupla (opcional, mas deixa imutável)
    return tuple(cartas_sorteadas)


# ----------------------------------------
# 3) CONVERTE VALOR NUMÉRICO EM CARTA VISUAL
# ----------------------------------------
def exibir_indice(indice):
    """
    Recebe um número (ex: 11)
    Retorna o símbolo correspondente (ex: 'J')
    """
    return baralho[indice]


# ----------------------------------------
# 4) CONVERTE A MÃO INTEIRA PARA EXIBIÇÃO
# ----------------------------------------
def exibir_mao(tupla_indice):
    """
    Recebe uma tupla de números.
    Converte cada número para sua representação visual.
    Retorna uma lista com as cartas formatadas.
    """
    
    # Para cada carta numérica na tupla,
    # aplica a função exibir_indice
    return [exibir_indice(carta) for carta in tupla_indice]


# ----------------------------------------
# 5) COMPARAÇÃO DAS CARTAS
# ----------------------------------------
def comparar(jogador1, jogador2):
    """
    Compara carta por carta na mesma posição.
    Conta quantas vezes cada jogador vence.
    Retorna os pontos de cada um.
    """
    
    pontos1 = 0
    pontos2 = 0
    
    # zip junta as duas mãos posição por posição
    # Exemplo:
    # (10,5,8)
    # (7,9,8)
    # vira:
    # (10,7), (5,9), (8,8)
    for carta1, carta2 in zip(jogador1, jogador2):
        
        if carta1 > carta2:
            pontos1 += 1  # jogador1 vence a rodada
            
        elif carta2 > carta1:
            pontos2 += 1  # jogador2 vence a rodada
            
        # Se forem iguais, ninguém ganha ponto
    
    return pontos1, pontos2


# ----------------------------------------
# 6) EXECUÇÃO DO PROGRAMA
# ----------------------------------------

# Cada jogador recebe 10 cartas
Jogador1 = sortear()
Jogador2 = sortear()

# Converte para formato visual (J, Q, K, A...)
cartas_a = exibir_mao(Jogador1)
cartas_b = exibir_mao(Jogador2)

# Compara os valores numéricos
pontos_a, pontos_b = comparar(Jogador1, Jogador2)


# ----------------------------------------
# 7) EXIBIÇÃO DOS RESULTADOS
# ----------------------------------------

print("=== RESULTADO ===")
print(f"Jogador A: {cartas_a}")
print(f"Jogador B: {cartas_b}")
print()

# Verifica quem venceu
if pontos_a > pontos_b:
    print(f"Jogador A venceu: {pontos_a} x {pontos_b}!")
    
elif pontos_b > pontos_a:
    print(f"Jogador B venceu: {pontos_b} x {pontos_a}!")
    
else:
    print(f"Empate! {pontos_a} x {pontos_b}")