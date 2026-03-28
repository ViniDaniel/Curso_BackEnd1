import random  # Importa o módulo 'random', usado para gerar números aleatórios

# ─── CONFIGURAÇÕES INICIAIS ───────────────────────────────────────────────────

total_questoes = 10  # Define que a prova terá 10 questões

# Dicionário que mapeia números (0 a 4) para letras de alternativas (a a e)
alternativas = {0:'a', 1:'b', 2:'c', 3:'d', 4:'e'}

# Dicionário que mapeia índices numéricos aos nomes dos candidatos
candidatos = {0:'Larissa', 1:'Alex', 2:'Julia'}


# ─── FUNÇÃO: SIMULAR RESPOSTAS ────────────────────────────────────────────────

def simular_questoes(grade, total):
    """
    Preenche uma lista (grade) com respostas aleatórias (a, b, c, d ou e).
    - grade:  a lista que receberá as respostas
    - total:  quantas respostas serão geradas
    """
    global alternativas  # Acessa o dicionário 'alternativas' definido fora da função

    n = 0  # Contador de questões respondidas

    while n < total:          # Repete até preencher todas as questões
        n += 1                # Incrementa o contador
        resposta = random.randint(0, 4)       # Sorteia um número de 0 a 4
        grade.append(alternativas[resposta])  # Converte o número para letra e adiciona à lista
    
    return grade  # Retorna a lista preenchida


# ─── FUNÇÃO: VERIFICAR ACERTO ─────────────────────────────────────────────────

def verificar_acertos(gabarito, candidato):
    """
    Compara uma resposta do gabarito com a resposta do candidato.
    Retorna '1' se acertou ou '0' se errou.
    """
    if gabarito == candidato:  # Se a resposta do candidato for igual à do gabarito...
        return '1'             # ...retorna '1' (acerto)
    else:
        return '0'             # ...caso contrário, retorna '0' (erro)


# ─── GERAÇÃO DO GABARITO ──────────────────────────────────────────────────────

gabarito = []                                    # Cria uma lista vazia para o gabarito
gabarito = simular_questoes(gabarito, total_questoes)  # Preenche o gabarito com respostas aleatórias


# ─── VARIÁVEIS DE CONTROLE DA COMPETIÇÃO ─────────────────────────────────────

correcoes = []       # Lista para guardar as correções (não usada no resultado final)
maior_acerto = 0     # Guarda a maior quantidade de acertos encontrada até o momento
total_cadidatos = len(candidatos)  # Conta quantos candidatos existem (resultado: 3)


# ─── LOOP PRINCIPAL: AVALIA CADA CANDIDATO ───────────────────────────────────

for i in range(total_cadidatos):  # Itera de 0 a 2 (um índice para cada candidato)

    print(f'Gabrito: {gabarito}')  # Exibe o gabarito oficial da prova

    candidato = []                                       # Cria uma lista vazia para as respostas do candidato
    candidato = simular_questoes(candidato, total_questoes)  # Gera respostas aleatórias para esse candidato
    print(f'{candidatos[i]}: {candidato}')               # Exibe as respostas do candidato pelo nome

    # map() aplica 'verificar_acertos' em cada par (gabarito[n], candidato[n]) simultaneamente
    # tuple() converte o resultado do map para uma tupla, ex: ('1','0','1','1',...)
    correcao = tuple(map(verificar_acertos, gabarito, candidato))

    acertos = correcao.count('1')  # Conta quantos '1' (acertos) existem na tupla
    print(f'{candidatos[i]}: {correcao} = {acertos} acertos.\n')

    # Verifica se este candidato tem mais acertos do que o melhor registrado até agora
    if acertos > maior_acerto:
        maior_acerto = acertos      # Atualiza o recorde de acertos
        vencedor = candidatos[i]    # Registra o nome do novo líder


# ─── RESULTADO FINAL ──────────────────────────────────────────────────────────

# Anuncia o vencedor e sua pontuação
print(f"O vencedor é o(a) {vencedor} com {maior_acerto} acertos.")

'''
## Resumo do Fluxo

1. Gera o gabarito aleatório (10 respostas)
       ↓
2. Para cada candidato (Larissa, Alex, Julia):
   ├── Gera respostas aleatórias
   ├── Compara com o gabarito usando map()
   └── Conta os acertos e verifica se é o novo líder
       ↓
3. Anuncia o vencedor'''