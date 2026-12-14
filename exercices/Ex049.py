''' Refaça o DESAFIO 009, mostrando a tabuada de um número que o usuário escolher, só que agora utilizando
o laço for '''

n = int(input('\nInforme um número inteiro qualquer para que seja exibida a tabuada do próprio.\n\nNúmero inteiro: '))
print('\n')
for c in range(0, 11):
    mult = n * c
    print('{} x {} = {}'.format(n, c, mult))