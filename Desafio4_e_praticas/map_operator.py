import operator  # Importa o módulo 'operator', que fornece funções equivalentes aos operadores matemáticos
                 # Ex: operator.mul(2, 3) faz a mesma coisa que 2 * 3


# ─── PARTE 1: MULTIPLICAÇÃO ENTRE DUAS LISTAS DIFERENTES ─────────────────────

lista1 = [1, 2, 3, 4, 5]  # Primeira lista de números
lista2 = [6, 7, 8, 9, 0]  # Segunda lista de números


def multiplica(lista1, lista2):
    """
    Multiplica os elementos de duas listas na mesma posição (índice a índice).
    Ex: lista1[0] * lista2[0] → 1 * 6 = 6
    """
    tam = len(lista1)   # Obtém o tamanho da lista (resultado: 5)
    resultado = []      # Cria uma lista vazia para guardar os produtos

    for indice in range(tam):           # Itera pelos índices de 0 a 4
        n1 = lista1[indice]             # Pega o elemento de lista1 na posição atual
        n2 = lista2[indice]             # Pega o elemento de lista2 na posição atual
        resultado.append(operator.mul(n1, n2))  # Multiplica n1 * n2 e adiciona ao resultado
                                                # operator.mul(n1, n2) é equivalente a n1 * n2

    return resultado  # Retorna a lista com todos os produtos


# ── ABORDAGEM 1: usando a função manual com loop ──────────────────────────────
retorno_no_map = multiplica(lista1, lista2)
print(retorno_no_map)  # Saída: [6, 14, 24, 36, 0]
#   1*6  2*7  3*8  4*9  5*0
#    6   14   24   36    0


# ── ABORDAGEM 2: usando map() diretamente ─────────────────────────────────────
# map(função, lista1, lista2) aplica 'operator.mul' em cada par de elementos
# É mais curto e faz exatamente o mesmo que a função acima
retorno_map = map(operator.mul, lista1, lista2)

# map() retorna um objeto especial (iterador), então usamos list() para convertê-lo em lista
print(list(retorno_map))  # Saída: [6, 14, 24, 36, 0]


# ─── PARTE 2: MULTIPLICAÇÃO DE UMA LISTA POR ELA MESMA (QUADRADO) ────────────


lista = [1, 2, 3, 4, 5]  # Lista que será usada duas vezes para elevar ao quadrado


# ── ABORDAGEM 1: usando list comprehension ────────────────────────────────────
# Para cada elemento 'n' da lista, calcula n * n
# É a forma mais pythônica e legível de fazer isso
retorno_comp = [n * n for n in lista]
print(retorno_comp)  # Saída: [1, 4, 9, 16, 25]
#                              1²  2²  3²  4²  5²


# ── ABORDAGEM 2: usando map() com a mesma lista duas vezes ────────────────────
# Ao passar 'lista' duas vezes, map() multiplica cada elemento por si mesmo
# lista[0] * lista[0] → 1 * 1 = 1
# lista[1] * lista[1] → 2 * 2 = 4 ... e assim por diante
retorno_map = map(operator.mul, lista, lista)
print(list(retorno_map))  # Saída: [1, 4, 9, 16, 25]

## Comparação Visual das Abordagens

'''PARTE 1 — Multiplicação entre listas diferentes:

  lista1:  [  1,   2,   3,   4,  5 ]
              ×    ×    ×    ×   ×
  lista2:  [  6,   7,   8,   9,  0 ]
             ↓    ↓    ↓    ↓   ↓
resultado: [  6,  14,  24,  36,  0 ]


PARTE 2 — Quadrado dos elementos (lista × ela mesma):

  lista:   [  1,   2,   3,   4,   5 ]
              ×    ×    ×    ×    ×
  lista:   [  1,   2,   3,   4,   5 ]
             ↓    ↓    ↓    ↓    ↓
resultado: [  1,   4,   9,  16,  25 ]'''