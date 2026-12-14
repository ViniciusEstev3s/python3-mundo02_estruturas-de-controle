''' Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.
Ex: APOS A SOPA '''

#1ª SOLUÇÃO

frase_og = str(input('\nInforme uma frase(ou palavra), informaremos se a própria é um palíndromo.\n\nR: '))
if ''.join(frase_og.upper().split()) == ''.join(frase_og.upper().split())[::-1]:
    print('\nÉ um Palíndromo')
else:
    print('\nNão é um Palíndromo')

#2ª SOLUÇÃO

'''
frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]
if inverso == junto:
    print('\nÉ um Palíndromo')
else:
    print('\nNão é um Palíndromo')
'''