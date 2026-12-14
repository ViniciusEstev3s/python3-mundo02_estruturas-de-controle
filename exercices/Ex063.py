''' Escreva um programa que leia um número n inteiro qualquer e mostre na tela os n primeiros elementos de
uma Sequência de Fibonacci.

Ex: 0 -> 1 -> 1 -> 2 -> 3 -> 5 -> 8 '''


primeiroTermo = 0
segundoTermo = 1
proximoTermo = 1

while True:
    try:
        nTermos = int(input('\nInforme a quantos termos da sequência Fibonacci deverão ser exibidos:\n\nN° Termos: '))
        break
    except ValueError:
        print('\n' + '~' * 70 + '\n' + ' ' * 24 + 'Insira um número válido' + '\n' + '~' * 70)

print('\n\n' + '=' * 70 + '\n' + ' ' * 24 + 'Sequência Fibonacci' + '\n' + '=' * 70)

if nTermos == 1:
    print('\n{}'.format(primeiroTermo))
    nTermos -= 1

elif nTermos == 2:
    print('\n{} -> {}'.format(primeiroTermo, segundoTermo))
    nTermos -= 2

elif nTermos == 3:
    print('\n{} -> {} -> {} ->'.format(primeiroTermo, segundoTermo, proximoTermo))
    nTermos -= 3

elif nTermos > 3:
    print('\n{} -> {} -> {}'.format(primeiroTermo, segundoTermo, proximoTermo), end='')
    nTermos -= 3

while nTermos != 0:
    primeiroTermo = segundoTermo
    segundoTermo = proximoTermo
    proximoTermo = primeiroTermo + segundoTermo
    nTermos -= 1

    print(' -> {}'.format(proximoTermo), end='')

print('\n\n' + '=' * 70)