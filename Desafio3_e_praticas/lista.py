print("\n------------------INSERT, APPEND and INDEX----------------------------------\n")

lista1 = ['maria', 23, ['porto alegre', 'Rio de Janeiro']]

lista1.insert(1, 'lucas') #insert escolha a posição que quero adicionar algo

lista1.append(25) #append é sempre no final

lista1.index(23) #index me diz aposição que o elemento se encontra na lista

print(lista1[2])

animais = ['cavalo', 'vaca', 'zebra']

a= animais.index('vaca')

print(a)

print("\n---------------------------POP-------------------------------------------\n")

lista2 = ['do', 're', 'mi', 'fa', 'sol', 'la', 'si']
lista2.pop() #Exclui o elemento 'si'
print(lista2) #Saída: ['do', 're', 'mi', 'fa', 'sol', 'la']
ultimo = lista2.pop() #Exclui o elemento 'la'
primeiro = lista2.pop(0) #Exclui o elemento 'do'
print(lista2) #Saída: ['re', 'mi', 'fa', 'sol']
print(ultimo) #Saída: ['la']
print(primeiro) #Saída: ['do']

print("\n----------------REMOVE and CLEAR----------------------------------------\n")

lista3 = ['do', 're', 'mi', 'fa', 'sol', 'la', 'si']
lista3.remove('do') #Exclui o elemento 'do'
print(lista3) #Saída: ['re', 'mi', 'fa', 'sol', 'la', 'si']
lista3.clear() #Exclui todos os elementos da lista
print(lista3) #Saída: []

print("\n-----------------SORT, LEN and REVERSE-----------------------------------------\n")

lista4 = [15, 23, 12, 5, 9, 2, 11]
lista4.sort() #Ordena a lista
print(lista4) #Saída: [2, 5, 9, 11, 12, 15, 23]
lista4.reverse() #Inverte a lista
print(lista4) #Saída: [23, 15, 12, 11, 9, 5, 2]
print(len(lista4)) #Saída: 7

print("\n-----------------FOR-----------------------------------------\n")

lista5 = ['do', 're', 'mi', 'fa', 'sol', 'la', 'si']
tamanho = len(lista5)
for indice in range(0, tamanho): #Usando range
    print(lista5[indice])
for elemento in lista5: #Usando in
    print((elemento))
    
    
tupla = "a", "e", "i", "o", "u"
print(tupla[0]) #Saída: a
print(tupla[-1]) #Saída: u
print(tupla[0:2]) #Saída: ('a', 'e) O número depois dos dois pontos é onde ele PARA, não onde ele inclui.