from collections import defaultdict, Counter, namedtuple


#defaultdict

cores = [('1', 'azul'), ('2', 'amarelo'), ('3', 'vermelho'), ('1', 'branco'), ('3', 'verde')]

cores_favoristas = defaultdict(list)

for chave, valor in cores:
    cores_favoristas[chave].append(valor)

print(cores_favoristas)

#Counter
cores1 = ['amarelo', 'azul', 'azul', 'verde', 'azul', 'vermelho', 'verde']

contador = Counter(cores1)

print(contador)

#namedtuple
Conta = namedtuple('Conta', 'numero titular saldo limite')

conta = Conta(numero='123-4', titular='Antonio', saldo=1234.52, limite=2000.00)

print(conta)

print(conta.titular)

