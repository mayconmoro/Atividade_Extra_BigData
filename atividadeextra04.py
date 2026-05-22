# ATIVIDADE (sem funções)
# O gerente de vendas de uma empresa precisa identificar quais vendedores atingiram a meta mensal.
# Desenvolva um programa que registre os dados de 3 vendedores, informando nome, região de atuação, valor total de vendas no mês e quantidade de vendas realizadas.
# Ao final, o sistema deve apresentar apenas os vendedores que atingiram a meta de R$ 5.000,00 em vendas.

import os

# Configuração de limpeza do terminal para cada input
os.system('cls')

# Nova lista
vendedores = []

# Variável pré definida
meta_vendas = 5000

for v in range(3):
    print(f'Vendedor {v+1}\n')
    vendedor = dict()
    vendedor['Nome'] = input('Digite o nome do Vendedor: ')
    print('\nEscolha a região:')
    print('1 - Norte')
    print('2 - Sul')
    print('3 - Sudeste')
    print('4 - Nordeste')
    opcao = int(input('Digite a opção: '))
    if opcao == 1:
        regiao = 'Norte'
    elif opcao == 2:
        regiao = 'Sul'
    elif opcao == 3:
        regiao ='Sudeste'
    elif opcao == 4:
        regiao ='Nordeste'
    else:
        print('Região inválida')
    vendedor['Região'] = regiao
    print(f'Região: {regiao}')
    vendedor['Vendas_mês'] = float(input('Digite o total de vendas no mês: '))
    vendedor['Qtd._vendas'] = int(input('Digite a quantidade de vendas realizadas no mês: '))

    if vendedor['Vendas_mês'] >= meta_vendas:        
        vendedores.append(vendedor)
    else:
        print(f'{vendedor["Nome"]} não atingiu a meta.')
    

for indice, vendedor in enumerate(vendedores, start=1):
    print(f'\nVendedor {indice}')
    
    for chave, valor in vendedor.items():
        print(f'{chave}: {valor}')
