produtos = {123:'Camisa',
            124:'Bota',
            125:'Calça jeans'}

vendas = [(123, 3, 25.55),
          (124, 2, 79.99),
          (125, 1, 99.99)]

item = 0
valor_total = 0
print('-' * 46)
print('C U P O M   F I S C A L'.center(46, ' '))
print("ITEM CÓDIGO DESCRIÇÃO QTD.UN.VL_UNIT(R$) ST VL")
print('-' * 46)


for i in range(0, len(vendas)):
    subtotal = 0
    item += 1
    produto = produtos.get(vendas[i] [0])
    quantidade = vendas[i] [1]
    valor = vendas[i] [2]
    subtotal += quantidade * valor
    valor_total += subtotal
    
    
    print(f'{str(item).ljust(4)} {vendas[i] [0]} {str(produto).rjust(37)}')

    print(f'{str(quantidade).rjust(11)} UN  X  {str(valor).ljust(6)} {str(subtotal).rjust(23)}')
    
    print("-" * 46)
    
print("TOTAL R$", str(valor_total).rjust((37)))
    
