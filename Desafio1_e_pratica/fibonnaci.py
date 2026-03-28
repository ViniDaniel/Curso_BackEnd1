n = int(input("Digite um numero: "))

primeiro = 0
segundo = 1


for i in range(n):
    print(primeiro)
    terceiro = primeiro + segundo
    primeiro = segundo
    segundo = terceiro
    
    