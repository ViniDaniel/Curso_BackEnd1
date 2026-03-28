a = float(input("Digite o 1° numero: "))
b = float(input("Digite o 2° numero: "))
c = float(input("Digite o 3° numero: "))



def ler_numeros(a, b, c):
    print(f"Numeros lidos são: {a}, {b} e {c}")

def calcular_soma(a, b, c):
    soma = a + b + c
    print(f"A soma dos numeros é igual a: {soma}")

def calcular_media(a, b, c):
    media = (a + b + c) / 3 
    print(f"A média dos numeros é igual a: {media}")

ler_numeros(a, b, c)

calcular_soma(a, b, c)

calcular_media(a, b, c)

