#aplicação com conjunto
n = 10
conjunto = set() #define um conjunto vazio

for i in range(n):
    conjunto.add(i)

print(f"O conunto criado foi: \n{conjunto}")

for item in conjunto:
    print(item)
    
    
#Aplicação sem conjunto em lista

n = 10
lista = []

for m in range(n):
    lista.append(m)

print(f"A lista criada foi: \n{lista}")

for m in range(n):
    print("%2d" % lista[m]) #esse %2d serve para efetuar espaçamento, como se fosse um css pro terminal
    


a = {1,2,3,4,5}
b = {1,7,3,9,10}



print(a.difference(b))


c = ['Olho', 'Casa', 'Abacate', 'Manga']
d = ['Uva', 'Casa', 'Manga', 'Nariz']

c1 = set(c)
d1 = set(d)

print(c1 and d1) #junto tudo e n repete nada

print(c1.difference(d1)) #o que tem de diferente no c1

print(c1.intersection(d1)) #o que tem nos dois

print(c1.intersection_update(d1)) #adiciona no c1

print(c1.union(d1)) #junto tudo e n repete nada igual o and