''' Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o menor peso lidos '''

maior_peso = 0
menor_peso = 999999999999

print('\nInforme o peso(kg) de 5 pessoas, o programa apontará o maior e menor peso.')
for c in range (1,6):
    peso = float(input('\n{}ª Pessoa --> PESO(kg): '.format(c)))
    if maior_peso < peso:
        maior_peso = peso
    elif menor_peso > peso:
        menor_peso = peso
print('\nO maior peso foi de {}kg e o menor peso foi de {}kg.'.format(maior_peso, menor_peso))