''' Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:
- O primeiro valor é maior
- O segundo valor é maior
- Não existe valor maior, os dois são iguais '''

n1 = int(input('\nInforme dois números, o programa comparará os próprios.\n\nPrimeiro número: '))
n2 = int(input('\nSegundo número: '))
if n1 > n2:
    print('\nO primeiro valor é maior.')
elif n2 > n1:
    print('\nO segundo valor é maior')
else:
    print('\nNão existe valor maior, os dois são iguais.')