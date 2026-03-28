dicionario = {13:'Alabama', 14:'Buda', 200:'Xavier'}

listad = [(123, 'Maurício'), (125, 'Maria'), (131, 'Manoela')]
dicionario1 = dict(listad)

print(dicionario[13])

dicionario[142] = 'Pedro'
print(dicionario)
dicionario.update({109:'João', 144:'Betânia'})#atualiza o dicionario
print(dicionario)

#para deletar
del dicionario[13]
print(dicionario)

for chave in dicionario:
    print(chave, dicionario[chave])
    
print(dicionario.keys()) #somente o numero, o 'id' basicamente
print(dicionario.values()) #o nome de referencia
print(dicionario.items()) #todo o item do dicionario, id e nome