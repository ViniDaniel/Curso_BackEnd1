itens=[1,2,3,4,5]
double = list(map(lambda x: x*2, itens))
print(double)

#lamda em pares
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = filter(lambda valor: valor % 2 == 0, numeros)
for par in pares:
    print(par)



users = [
 {
 "id": 1,
 "name": "Allan",
 "age": 25,
 "profile _ picture": "http://...",
 "city": "São Paulo"
 },
 {
 "id": 2,
 "name": "Julie",
 "age": 29,
 "profile _ picture": "http://...",
 "city": "Curitiba"
 },
 {
 "id": 3,
 "name": "Pedro",
 "age": 31,
 "profile _ picture": "http://...",
 "city": "Rio de Janeiro"
 }
]

def users_over_25(user):
    return user['age'] > 25

filtered_users = filter(users_over_25, users)
list(filtered_users)



filtered_users1 = filter(lambda user: user["age"] > 25, users)
list(filtered_users1)

for fi in filtered_users1:
    print(fi)