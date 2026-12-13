''' Crie um progra22ma que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário
digitar o valor 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma
entre eles (desconsiderando o flag) '''

valorUser = contaLoop = 0
soma = -999

while valorUser != 999:
    print('='*80 + '\nInforme um número qualquer, o próprio entrará em uma soma. [999 -> \033[91mPARAR A SOMA\033[0m]')
    valorUser = int(input('N°: '))
    print('=' * 80, end='\n\n')
    soma += valorUser
    contaLoop += 1

print('~'*80+'\n'+' '*20+'A soma dos {} números, resultou em \033[92m{}\033[0m!\n'.format(contaLoop-1, soma)+'~'*80)