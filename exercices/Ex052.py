''' Faça um programa que leia um número inteiro e diga se ele é ou não um número primo '''

num = int(input('\nInforme um número inteiro, iremos informar se ele é um número primo.\n\nNúmero: '))
print('\n')
div = 0
for c in range (1, num+1):
    if num % c == 0:
        div += 1
        print('\033[92m{}'.format(c), end=' ')
    else:
        print('\033[91m{}'.format(c), end=' ')
if div == 2:
    print('\n\n\033[0mO número foi divisível apenas duas vezes, portanto, é \033[92mPRIMO \033[0m!')
else:
    print('\n\nO número foi divisível por {} vezes, portanto, não é \033[91mPRIMO \033[0m!'.format(div))