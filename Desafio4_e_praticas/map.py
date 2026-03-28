def drobro(n):
    return n * 2

numeros = (7, 6, 8, 10, 3)
numerosdrobrados = map(drobro, numeros)
print(tuple(numerosdrobrados))

def capitaliza(m):
    return m.capitalize()

animais = 'cão', 'rato', 'passaro'
animais_c = map(capitaliza, animais)
print(tuple(animais_c))

lista = ['a', 'ab', 'abc']
retorno = map(len, lista)
print(tuple(retorno))

lista1 = ['a', 'f', 'C']
lista2 = ['c', '2', '1']
lista3 = ['5', 'A', 'd']
retorno = map(max, lista1, lista2, lista3)
print(list(retorno))