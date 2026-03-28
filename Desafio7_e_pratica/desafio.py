itens = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

soma = lambda x: sum(x)

total = soma(itens)

print(total)

#resposta

'''Para resolver a questão, é preciso utilizar a função lambda ( ) com a função reduce ( ), responsável por aplicar uma função em todos os valores passados em forma de lista, e retornar apenas um valor.

Obtendo:'''

from functools import reduce

soma = reduce ((lambda x, y: x + y), [1,2,3,4,5,6,7,8,9,10])

print (soma)