'''Elabore um programa que calcule o valor a ser pago por um produto, considerando seu preço normal e condição de
pagamento:
- à vista dinheiro/cheque:
10% de desconto.
- à vista no cartão:
5% de desconto.
- em até 2x no cartão:
preço normal.
- 3x ou mais no cartão:
20% de juros. '''

preco_prod = float(input('\nInforme o preço do produto.\n\nPreço: R$'))
print('\nInforme o método de pagamento:')
print('\n\033[94m(1)' '\033[0m - À vista dinheiro/cheque ' + '\033[92m--->' + '\033[0m 10% de desconto')
print('\n\033[94m(2)' '\033[0m - À vista no cartão ' + '\033[92m--->' + '\033[0m 5% de desconto')
print('\n\033[94m(3)' '\033[0m - Até em 2x no cartão ' + '\033[92m--->' + '\033[0m Preço normal')
print('\n\033[94m(4)' '\033[0m - 3x ou mais no cartão ' + '\033[92m--->' + '\033[0m 20% de juros')
modo_pag = int(input('\n\nMétodo de Pagamento: '))
if modo_pag == 1:
    valor_total = preco_prod - (preco_prod * 0.1)
    print('\nO valor a ser pago será de R${:.2f}'.format(valor_total))
elif modo_pag == 2:
    valor_total = preco_prod - (preco_prod * 0.05)
    print('\nO valor a ser pago será de R${:.2f}'.format(valor_total))
elif modo_pag == 3:
    valor_total = preco_prod
    print('\nO valor a ser pago será de R${:.2f}'.format(valor_total))
elif modo_pag == 4:
    valor_total = preco_prod + (preco_prod * 0.2)
    print('\nO valor a ser pago será de R${:.2f}'.format(valor_total))
else:
    print('\nOPÇÃO INDISPONÍVEL')