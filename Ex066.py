''' Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário
digitar o valor 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma
entre eles (desconsiderando o flag).'''

valorUser = soma = contaLoop = 0

while True:
    print('\n' + '=' * 80)
    print('Informe um número qualquer, o próprio entrará em uma soma. [999 -> \033[91mPARAR A SOMA\033[0m]\n')
    while True:
        try:
            valorUser = int(input('N°: '))
            break
        except ValueError:
            print('=' * 80 + '\n' + ' '* 26 + 'Insira um número válido\n' + '=' * 80)
    print('=' * 80, end='\n\n')
    if valorUser == 999:
        break
    soma += valorUser
    contaLoop += 1

print('~'*80+'\n'+' '*20 + 'A soma dos {} números, resultou em \033[92m{}\033[0m!\n'.format(contaLoop, soma) + '~' * 80)