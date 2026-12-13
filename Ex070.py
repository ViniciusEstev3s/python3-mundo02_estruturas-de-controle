''' Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai
continuar. No final, mostre:
A) Qual é o total gasto na compra;
B) Quantos produtos custam mais de R$1000;
C) Qual é o nome do produto mais barato. '''

nomeProduto = 'z'
menorProduto = 'y'
valorProduto = 0
superiorMil = 0
menorValor = 0
contador = 0
totalGasto = 0

while True:
    contador += 1
    respContinuar = 'z'

    print('\n' + '=-' * 50 + '\n' + ' ' * 40 + 'COLETANDO DADOS' + '\n' + '=-' * 50)
    nomeProduto = str(input('\nInforme o nome do produto: '))
    print('\n' + '=-' * 50)

    while True:
        try:
            valorProduto = float(input('\nInforme o valor do produto: R$'))
            break
        except ValueError:
            print('\n'+'=-'*50+'\n'+' '*40+'VALOR INVÁLID0'+'\n'+'=-'*50)

    if valorProduto > 1000:
        superiorMil += 1

    if contador == 1:
        menorProduto = nomeProduto
        menorValor = valorProduto

    elif valorProduto < menorValor:
        menorProduto = nomeProduto
        menorValor = valorProduto

    totalGasto += valorProduto
    print('\n' + '=-' * 50)

    while respContinuar != 'S' and respContinuar != 'N':
        respContinuar = str(input('\nDeseja continuar? [S/N]\n\nResposta: ')).upper()
        if respContinuar != 'S' and respContinuar != 'N':
            print('\n'+'=-'*50+'\n'+' '*40+'OPÇÃO INVÁLIDA'+'\n'+'=-'*50)

    if respContinuar == 'N':
        print('\n' + '=-' * 50 + '\n' + ' ' * 38 + 'FIM DA COLETA DADOS' + '\n' + '=-' * 50)
        break

print('\nTotal gasto: R${:.2f}'.format(totalGasto))
print('\nNúmero de produtos que tiveram o valor superior a R$1000: {}'.format(superiorMil))
print('\nProduto mais barato: {}, custando R${:.2f}\n\n'.format(menorProduto, menorValor) + '=-' * 50)