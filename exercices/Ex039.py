'''Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
- Se ele ainda vai se alistar ao serviço militar;
- Se é a hora de se alistar;
- Se já passou do tempo de alistamento.
Seu programa também deverá mostrar o tempo que falta ou que passou do prazo. '''

from datetime import *
ano_nasc = int(input('\nInforme o seu ano de nascimento:\n\nAno: '))
if date.today().year - ano_nasc == 18:
    print('\nÉ hora de se alistar!!!')
elif date.today().year - ano_nasc < 18:
    print('\nAinda não chegou a hora de se alistar!!!')
else:
    print('\nJá passou da hora de se alistar!!!')