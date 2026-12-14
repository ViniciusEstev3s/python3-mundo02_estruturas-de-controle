''' Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares, se
o valor dígitado for ímpar, desconsidere-o '''

import os

def limpar_tela():
    os.system('cls')

soma=0
for c in range(1,7):
    num = int(input('\nInforme 6 números inteiros, mostraremos a soma dos números pares.\n\n{}° Número: '.format(c)))
    limpar_tela()
    if num % 2 == 0:
        soma += num
print('\nO resultado da soma dos números pares é equivalente a {}!'.format(soma))