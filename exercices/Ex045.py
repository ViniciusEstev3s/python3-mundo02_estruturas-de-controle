'''Crie um programa que faça o computador jogar jokenpô com você.'''

from random import choice

pedra = str("      _______\n_____' _______)\n        _______)\n        _______)\n       _______)\n-----.______)")
papel = str("    _______\n---'   ____)____\n          ______)\n          _______)\n         _______)\n---.__________)")
tesoura = str("    _______\n---'   ____)____\n          ______)\n       __________)\n      (____)\n---.__(___)")

print('\nEscolha uma ação:\n\n\033[94m(1)' '\033[0m - Pedra ')
print('\n\033[94m(2)' '\033[0m - Papel ')
print('\n\033[94m(3)' '\033[0m - Tesoura ')

acao_pessoa = int(input('\nNº Ação: '))
acao_maquina = choice([pedra, papel, tesoura])

print('\nAção da Máquina:\n\n{}\n'.format(acao_maquina))

if acao_pessoa == 1 and acao_maquina == pedra or acao_pessoa == 2 and acao_maquina == papel:
    if acao_maquina == pedra:
        print('A máquina jogou ' '\033[94mPEDRA' '\033[0m!')
    elif acao_maquina == papel:
        print('A máquina jogou ' '\033[94mPAPEL' '\033[0m!')
    elif acao_maquina == tesoura:
        print('A máquina jogou ' '\033[94mTESOURA' '\033[0m!')
    print('\n\033[93mEmpatou!')
elif acao_pessoa == 3 and acao_maquina == tesoura:
    if acao_maquina == pedra:
        print('A máquina jogou ' '\033[94mPEDRA' '\033[0m!')
    elif acao_maquina == papel:
        print('A máquina jogou ' '\033[94mPAPEL' '\033[0m!')
    elif acao_maquina == tesoura:
        print('A máquina jogou ' '\033[94mTESOURA' '\033[0m!')
    print('\n\033[93mEmpatou!')
elif acao_pessoa == 1 and acao_maquina == papel or acao_pessoa == 2 and acao_maquina == tesoura:
    if acao_maquina == pedra:
        print('A máquina jogou ' '\033[94mPEDRA' '\033[0m!')
    elif acao_maquina == papel:
        print('A máquina jogou ' '\033[94mPAPEL' '\033[0m!')
    elif acao_maquina == tesoura:
        print('A máquina jogou ' '\033[94mTESOURA' '\033[0m!')
    print('\n\033[91mPerdeu!')
elif acao_pessoa == 3 and acao_maquina == pedra:
    if acao_maquina == pedra:
        print('A máquina jogou ' '\033[94mPEDRA' '\033[0m!')
    elif acao_maquina == papel:
        print('A máquina jogou ' '\033[94mPAPEL' '\033[0m!')
    elif acao_maquina == tesoura:
        print('A máquina jogou ' '\033[94mTESOURA' '\033[0m!')
    print('\n\033[91mPerdeu!')
elif acao_pessoa == 1 and acao_maquina == tesoura or acao_pessoa == 2 and acao_maquina == pedra:
    if acao_maquina == pedra:
        print('A máquina jogou ' '\033[94mPEDRA' '\033[0m!')
    elif acao_maquina == papel:
        print('A máquina jogou ' '\033[94mPAPEL' '\033[0m!')
    elif acao_maquina == tesoura:
        print('A máquina jogou ' '\033[94mTESOURA' '\033[0m!')
    print('\n\033[92mGanhou!')
elif acao_pessoa == 3 and acao_maquina == papel:
    if acao_maquina == pedra:
        print('A máquina jogou ' '\033[94mPEDRA' '\033[0m!')
    elif acao_maquina == papel:
        print('A máquina jogou ' '\033[94mPAPEL' '\033[0m!')
    elif acao_maquina == tesoura:
        print('A máquina jogou ' '\033[94mTESOURA' '\033[0m!')
    print('\n\033[92mGanhou!')