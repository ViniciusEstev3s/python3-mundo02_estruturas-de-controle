''' Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador PERDER,
mostrando o total de vitórias consecutivas que ele conquistou no final do jogo. '''

from random import randrange

while True:
    numeroUser = numeroComputador = resultadoJogo = numeroVitorias = 0
    numeroComputador = randrange(11)
    parImpar = 'y'
    print('=' * 80 + '\n' + ' ' * 29 + 'GAME - PAR OU ÍMPAR\n' + '=' * 80)
    while True:
        try:
            numeroUser = int(input('\nEscolha um número.\n\nN°: '))
            break
        except ValueError:
            print('\n' + '=' * 80 + '\n' + ' ' * 27 + 'INFORME UM NÚMERO VÁLIDO\n' + '=' * 80)
    print('\n' + '=' * 80 + '\n' + ' ' * 32 + 'PAR OU ÍMPAR\n' + '=' * 80)
    while parImpar != 'I' and parImpar != 'P':
        parImpar = str(input('\nVocê escolhe par ou ímpar?[\033[92mP/I\033[0m]\n\nResposta: ')).upper()
        if parImpar != 'I' and parImpar != 'P':
            print('\n' + '=' * 80 + '\n' + ' ' * 27 + 'INFORME UMA OPÇÃO VÁLIDA\n' + '=' * 80)
    resultadoJogo = numeroComputador + numeroUser
    if resultadoJogo % 2 > 0 and parImpar == 'I':
        print('\n' + '~' * 80 + '\n' + ' ' * 35 + 'VOCÊ VENCEU!\n' + '~' * 80)
        print('\n\nA máquina jogou o número {}!'.format(numeroComputador) + '\n\n' + '~' * 80)
        numeroVitorias += 1
    elif resultadoJogo % 2 == 0 and parImpar == 'P':
        print('\n' + '~' * 80 + '\n' + ' ' * 35 + 'VOCÊ VENCEU!\n' + '~' * 80)
        print('\n\nA máquina jogou o número {}!'.format(numeroComputador) + '\n\n' + '~' * 80)
        numeroVitorias += 1
    elif resultadoJogo % 2 > 0 and parImpar == 'P':
        print('\n' + '~' * 80 + '\n' + ' ' * 35 + 'VOCÊ PERDEU!\n' + '~' * 80)
        print('\n\nA máquina jogou o número {}!'.format(numeroComputador) + '\n\n' + '~' * 80)
        break
    elif resultadoJogo % 2 == 0 and parImpar == 'I':
        print('\n' + '~' * 80 + '\n' + ' ' * 35 + 'VOCÊ PERDEU!\n' + '~' * 80)
        print('\n\nA máquina jogou o número {}!'.format(numeroComputador) + '\n\n' + '~' * 80)
        break
print('\n' + '=' * 80 + '\n' + ' ' * 37 + 'RESULTADO\n' + '=' * 80)
print('\n' + ' ' * 30 + 'Você venceu {} vezes!'.format(numeroVitorias) + '\n\n' + '=' * 80)