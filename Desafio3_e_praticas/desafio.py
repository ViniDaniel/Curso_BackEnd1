#catálogo


    
catalogo = {}
    
def incluir(catalogo, nome, telefone):
      catalogo[nome] = telefone
      return f"{nome} incluido com sucesso"
def excluir(catalogo, nome):
    if nome in catalogo:
        del catalogo[nome]
        return f"{nome} excluido"
    else:
        return "contato não encontrado"
    
def pesquisar(catalogo, nome):
    if nome in catalogo:
        return f"Telefone: {catalogo[nome]}"
    else:
        return "Contato não encontrado"

def imprimir(catalogo):
    for nome, telefone in catalogo.items():
        print(f'{nome} --- {telefone}')        

while True:
    print("\n 1 - Incluir")
    print("\n 2 - Excluir")
    print("\n 3 - Pesquisar")
    print("\n 4 - Imprimir")
    print("\n 5 - Sair")
    
    escolha = input("Escola: ")
    
    if escolha == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        print(incluir(catalogo, nome, telefone))
        
    elif escolha == "2":
        nome = input("Digite o nome para excluir: ")
        print(excluir(catalogo,nome))
    
    elif escolha == "3":
        nome = input("Digite o nome para pesquisar: ")
        print(pesquisar(catalogo, nome))
    
    elif escolha == "4":
        imprimir(catalogo)
    
    elif escolha == "5":
        print("Programa encerrado")
        break
    
    else:
        print("Opção inválida")
        
        
