'''Imagine que seu chefe lhe pediu para implementar um programa que realize a união do conteúdo de três listas contendo valores inteiros, garantindo ao mesmo tempo que o resultado não contenha valores duplicados. Utilizando os tipos de dados list e set resolva o problema. Você pode utilizar valores arbitrários dentro das listas.'''

lista1 = set([1, 2, 3, 4, 5])
lista2 = set([2, 6, 7, 4, 8])
lista3 = set([9, 1, 7, 0, 8])


print(lista1.union(lista2).union(lista3))