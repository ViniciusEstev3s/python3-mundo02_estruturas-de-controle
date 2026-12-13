''' Faça um programa que leia a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário.
O programa será interrompido quando o número solicitado for negativo.'''

numero = 0

while True:
    print('\n' + '=' * 120, end='\n' + ' ' * 13)
    print('Informe um número, o programa retornará a tabuada do próprio. [\033[91mPARAR\033[0m -> Número Negativo]')
    print('=' * 120)
    while True:
        try:
            numero = int(input('\nNúmero: '))
            print('\n' + '=' * 120)
            break
        except ValueError:
            print('\n' + '=' * 120)
            print('\n' + '~' * 120 + '\n' + ' ' * 46 + 'Insira um número válido\n' + '~' * 120)
    if numero < 0:
        break
    print('')
    for contaLoop in range(0, 11):
        resultado = numero * contaLoop
        print(' ' * 54 + '{} x {} = {}'.format(numero, contaLoop, resultado))