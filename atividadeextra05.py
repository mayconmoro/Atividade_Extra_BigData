# Atividade PTD (sem funções)

# Uma empresa está realizando um processo seletivo para preenchimento de vagas e precisa organizar o cadastro dos candidatos.
# Desenvolva um programa que registre os dados de 5 pessoas interessadas na vaga. 
# Apenas candidatos com 18 anos ou mais poderão se candidatar. As informações coletadas serão: nome, idade, telefone, e-mail e formação acadêmica.
# Ao final, o sistema deve exibir a lista de candidatos com cadastro realizado.

# configuração
import os

# Limpeza do terminal
os.system('cls')

# Constante definida para os candidatos
IDADE_MINIMA = 18

# Lista de Candidatos
candidatos = []

# Entrada das informações pelo usuário
for i in range(3):
    print(f'\nCandidato Nº {i+1}')

    candidato = dict()

    candidato['Nome'] = input('Digite o nome do canditato: ')
    candidato['Telefone'] = input('Digite o número de telefone: ')
    candidato['E-mail'] = input('Digite o e-mail de contato: ')
    print('\nSelecione o nível acadêmico:')
    print('1 - Ensino Médio Completo')
    print('2 - Ensino Superior Incompleto')
    print('3 - Ensino Superior Completo')
    print('4 - Pós Graduado')
    opcao = int(input('Digite a escolaridade: '))    
    if opcao == 1:
        formacao_academica = 'Ensino Médio Completo'
    elif opcao == 2:
        formacao_academica = 'Ensino Superior Incompleto'
    elif opcao == 3:
        formacao_academica ='Ensino Superior Completo'
    elif opcao == 4:
        formacao_academica ='Pós Graduado'
    else:
        print('Outros')
    candidato['Formação Acadêmica'] = formacao_academica
    print(f'Formação: {formacao_academica}')
    candidato['Idade'] = int(input('Digite a idade: '))
    if candidato['Idade'] >= IDADE_MINIMA:
        candidatos.append(candidato)
    else:
        print(f'Candidato Menor de idade')

    # Saída
    for indice, candidato in enumerate(candidatos, start=1):
        print(f'\nCandidato {indice}')
    
        for chave, valor in candidato.items():
            print(f'{chave}: {valor}')

