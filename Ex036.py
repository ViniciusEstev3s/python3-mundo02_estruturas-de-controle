'''Escreva um programa para aprovar um empréstimo bancário para a compra de uma casa. O programa vai perguntar
o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o empréstimo será
negado.'''


print('\n===EMPRÉSTIMO==BANCÁRIO===\n')
valor_casa = float(input('\nInforme o valor da casa que o empréstimo será destinado.\n\nValor: R$'))
valor_salario = float(input('\nInforme o valor de seu salário mensal.\n\nValor: R$'))
anos_pagamento = int(input('\nInforme em quantos anos tens pretensão de pagar o empréstimo.\n\nAnos: '))
meses_pagamento = anos_pagamento * 12
valor_parcela = valor_casa / meses_pagamento
if valor_parcela > (valor_salario * 0.3):
    print('\nDevido ao valor da parcela exceder 30% de seu salário mensal, o empréstimo foi negado.')
else:
    print('\nSeu empréstimo foi aprovado! Tenha um bom uso.\nValor da Parcela: R${:.2f}'.format(valor_parcela))
