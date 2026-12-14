''' Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa mostre:
- A média de idade do grupo;
- Qual é o nome do homem mais velho;
- Quantas mulheres tem menos de 21 anos.
'''

import os

def limpar_tela():
    os.system('cls')

idade_total = 0
m_jovem = 0
idade_homem = 0
nome_homem = str

print('\nInforme o nome, idade e sexo de quatro pessoas, o programa irá analisar os dados.')
for c in range (1,5):
    print('\n========== {}ª Pessoa =========='.format(c))
    nome = str(input('Nome: '))
    idade = int(input('\nIdade: '))
    sexo = str(input('\nSexo(F/M): ')).upper()
    print('===============================')
    limpar_tela()
    idade_total += idade
    if sexo == 'M' and idade > idade_homem:
        idade_homem = idade
        nome_homem = nome
    if sexo == 'F' and idade < 21:
        m_jovem += 1
print('\nMédia de idade do grupo: {} Anos;\n\nHomem mais velho: {};'.format(idade_total / c, nome_homem))
print('\nMulheres abaixo de 20 anos: {} Mulheres.'.format(m_jovem))