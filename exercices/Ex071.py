'''Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será
o valor a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues.

Obs: Considere que o caixa possui cédulas de R$50,00; R$20,00; R$10,00; R$1,00.'''

valorSaque = 0
cedulaCinquenta = 0
cedulaVinte = 0
cedulaDez = 0
cedulaUm = 0

print('\n' + '=-' * 50 + '\n' + ' ' * 40 + 'COLETANDO DADOS' + '\n' + '=-' * 50)
while True:
    try:
        valorSaque = int(input('\nInforme o valor a ser sacado: R$'))
        break
    except ValueError:
        print('\n'+'=-'*50+'\n'+' '*40+'VALOR INVÁLID0'+'\n'+'=-'*50)
print('\n'+'=-'*50+'\n'+' '*40+'SAQUE EFETUADO'+'\n'+'=-'*50 + '\n')
if valorSaque >= 50:
    cedulaCinquenta = valorSaque // 50
    valorSaque %= 50
    print('{} NOTAS DE R$50,00'.format(cedulaCinquenta))
if valorSaque >= 20:
    cedulaVinte = valorSaque // 20
    valorSaque %= 20
    print('{} NOTAS DE R$20,00'.format(cedulaVinte))
if valorSaque >= 10:
    cedulaDez = valorSaque // 10
    valorSaque %= 10
    print('{} NOTAS DE R$10,00'.format(cedulaDez))
if valorSaque >= 1:
    cedulaUm = valorSaque // 1
    valorSaque %= 1
    print('{} NOTAS DE R$1,00'.format(cedulaUm))
print('\n' + '=-' * 50)
