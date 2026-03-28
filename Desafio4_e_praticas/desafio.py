#cartas
import random
import operator

baralho = {2:'2',3:'3',4:'4',5:'5',6:'6',7:'7',8:'8',9:'9',10:'10',11:'J',12:'Q',13:'K',14:'A'}

def sortear():
    total = 10
    indice = []
    
    for i in range(total):
        carta = random.sample(range(2, 15), 10)
        indice.append(carta)
    return tuple(indice)

def exibir_indice(indice):
    return baralho[indice]

def exibir_mao(tupla_indice):
    return list(map(exibir_indice, tupla_indice))

def comparar(Jogador1, Jogador2):
    resultado1 = tuple(map(operator.gt, Jogador1, Jogador2))
    
    resultado2 = tuple(map(operator.gt, Jogador2, Jogador1))
    
    pontos1 = resultado1.count(True)
    pontos2 = resultado2.count(True)
    
    return pontos1, pontos2


Jogador1 = sortear()
Jogador2 = sortear()


cartas_a = exibir_mao(Jogador1)
cartas_b = exibir_mao(Jogador2)


pontos_a, pontos_b = comparar(Jogador1, Jogador2)


print(f"Jogador A: {cartas_a}")
print(f"Jogador B: {cartas_b}")
print()


if pontos_a > pontos_b:
    print(f"Jogador A venceu: {pontos_a} x {pontos_b}!")
elif pontos_b > pontos_a:
    print(f"Jogador B venceu: {pontos_b} x {pontos_a}!")
else:
    print(f"Empate! {pontos_a} x {pontos_b}")