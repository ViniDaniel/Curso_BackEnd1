import operator
import random

# ─── CONFIGURAÇÕES ────────────────────────────────────────────────────────────

total_questoes = 9   # Quantidade de questões na prova
maximo_iguais  = 2   # Máximo de questões permitidas na mesma posição entre as versões
tentativas     = 0   # Contador de tentativas para gerar versões válidas

# ─── GERAÇÃO DAS QUESTÕES BASE ────────────────────────────────────────────────

# Gera a lista base de questões embaralhada (números de 1 até total_questoes)
questoes = random.sample(range(1, total_questoes + 1), total_questoes)
print(f"Questões disponíveis: {questoes}")

# ─── LOOP: GERA VERSÕES ATÉ QUE A CONDIÇÃO SEJA ATENDIDA ─────────────────────

# Começa com total_iguais alto para forçar a entrada no loop
total_iguais = total_questoes

while total_iguais > maximo_iguais:
    tentativas += 1

    # Gera as duas versões da prova embaralhando as questões de forma independente
    prova_a = random.sample(questoes, total_questoes)
    prova_b = random.sample(questoes, total_questoes)

    # Compara posição a posição usando operator.eq (equivalente a ==)
    comparacao = tuple(map(operator.eq, prova_a, prova_b))

    # Conta quantas posições são iguais nas duas versões
    total_iguais = comparacao.count(True)

print(f"\nProvas geradas após {tentativas} tentativa(s).")

# ─── RELATÓRIO DETALHADO ──────────────────────────────────────────────────────

print(f"\n{'─'*45}")
print(f"{'Posição':<10} {'Prova A':<12} {'Prova B':<12} {'Igual?'}")
print(f"{'─'*45}")

for i in range(total_questoes):
    igual = "✔ SIM" if comparacao[i] else "✘ não"
    print(f"{i+1:<10} {prova_a[i]:<12} {prova_b[i]:<12} {igual}")

print(f"{'─'*45}")

# ─── RESULTADO FINAL ──────────────────────────────────────────────────────────

print(f"\nProva A: {prova_a}")
print(f"Prova B: {prova_b}")
print(f"\nQuestões na mesma posição: {total_iguais} de {total_questoes}")
print(f"Limite permitido:          {maximo_iguais} de {total_questoes}")

# Verifica se as provas são suficientemente diferentes
if total_iguais == 0:
    print("\n✔ Nenhuma questão coincide! Versões completamente distintas.")
elif total_iguais <= maximo_iguais:
    print(f"\n✔ Provas aprovadas! Apenas {total_iguais} coincidência(s), dentro do limite.")
else:
    print(f"\n✘ Provas reprovadas! {total_iguais} coincidências excedem o limite de {maximo_iguais}.")




'''## Exemplo de Saída
```
Questões disponíveis: [4, 7, 1, 9, 3, 6, 2, 8, 5]

Provas geradas após 3 tentativa(s).

─────────────────────────────────────────────
Posição    Prova A      Prova B      Igual?
─────────────────────────────────────────────
1          3            7            ✘ não
2          9            2            ✘ não
3          1            1            ✔ SIM
4          6            4            ✘ não
5          2            9            ✘ não
6          4            6            ✘ não
7          7            3            ✘ não
8          5            8            ✘ não
9          8            5            ✘ não
─────────────────────────────────────────────

Prova A: [3, 9, 1, 6, 2, 4, 7, 5, 8]
Prova B: [7, 2, 1, 4, 9, 6, 3, 8, 5]

Questões na mesma posição: 1 de 9
Limite permitido:          2 de 9

✔ Provas aprovadas! Apenas 1 coincidência(s), dentro do limite.
```

---

## Fluxo Geral
```
Gerar lista base de questões
         ↓
  Embaralhar Prova A
  Embaralhar Prova B
         ↓
  Comparar posição a posição
         ↓
  total_iguais > maximo_iguais?
     Sim → voltar e tentar de novo
     Não → exibir relatório e resultado'''