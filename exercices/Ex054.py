''' Crie um programa que leia o ano de nascimento de sete pessoas. No final, mostre quantas pessoas ainda não
atingiram a maioridade e quantas já são maiores '''

from datetime import datetime

c_maior = 0
c_menor = 0

print('\nInforme o ano de nascimento de 7 pessoas, diremos qual já atingiu a maioridade ou não.')
for c in range (1,8):
    ano_nasc = int(input('\n{}ª Pessoa --> ANO DE NASCIMENTO: '.format(c)))
    if (datetime.now().year - ano_nasc) >= 18:
        c_maior += 1
    else:
        c_menor += 1
print('\nDas 7 pessoas, {} possuem maioridade e {} não possuem maioridade!'.format(c_maior, c_menor))