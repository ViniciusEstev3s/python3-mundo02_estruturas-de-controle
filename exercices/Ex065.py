''' Crie um programa que leia vários números inteiros pelo teclado. No final da execução mostre a média entre
todos os valores e qual foi o menor e o maior valores lidos. O programa deve perguntar ao usuário se ele quer ou
não continuar a digitar valores '''

respostaContinuar = 'S'
numInteiro = 0
contadorLoop = 0
somaValores = 0
mediaValores = 0
menorValor = 0
maiorValor = 0

while respostaContinuar.upper() == 'S':
    while True:
        try:
            print('\n' + '=' * 70)
            numInteiro = int(input('\nInforme um número inteiro, retornaremos média, menor e o maior valor.\n\nN°: '))
            print('\n' + '=' * 70)
            break
        except ValueError:
            print('\n' + '=' * 70)
            print('\n' + '~' * 70 + '\n' + ' ' * 24 + 'Insira um número válido' + '\n' + '~' * 70)

    if numInteiro > maiorValor:
        maiorValor = numInteiro
    if menorValor == 0:
        menorValor = numInteiro
    elif numInteiro < menorValor:
        menorValor = numInteiro

    contadorLoop += 1
    somaValores += numInteiro
    respostaContinuar = 'z'

    while respostaContinuar.upper() != 'S' and respostaContinuar.upper() != 'N':
        respostaContinuar = str(input('\nDeseja continuar inserindo valores?\n\n[\033[92mS\033[0m/\033[91mN\033[0m]: '))
        if respostaContinuar.upper() != 'S' and respostaContinuar.upper() != 'N':
            print('\n' + '~' * 70 + '\n' + ' ' * 24 + 'Insira uma resposta válida' + '\n' + '~' * 70)

mediaValores = somaValores / contadorLoop

print('\n' + '=' * 30 + '\n' + ' ' * 10 + 'RESULTADOS\n' + '=' * 30 + '\nSoma dos Valores: {}'.format(somaValores))
print('Média dos valores: {}\nMenor valor: {}\nMaior valor: {}'.format(mediaValores, menorValor, maiorValor))
print('=' * 30)