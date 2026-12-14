''' Faça um programa que leia um número qualquer e mostre seu fatorial.
Ex:
5! = 5x4x3x2x1 = 120 '''

num = int(input('\nInforme um número inteiro, o programa mostrará sua fatorial.\n\nNúmero: '))
fat = num
print('\n{}! = {}'.format(num, num), end='')
while fat != 1:
    fat -= 1
    num *= fat
    print(' x {}'.format(fat), end='')
print(' = {}'.format(num))