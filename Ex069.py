'''Crie um programa que leia a idade e o sexo de várias pessoas, a cada pessoa cadastrada, o programa deverá
perguntar se o usuário quer ou não continuar.
No final, mostre:
A) Quantas pessoas tem mais de 18 anos.
B) Quantos homens foram cadastrados.
C) Quantas mulheres tem menos de 20 anos'''

idade = 0
idadeAdulta = 0
quantHomens = 0
quantMulheres = 0

while True:
    sexo = 'x'
    respContinuar = 'z'
    print('\n'+'=-'*50+'\n'+' '*40+'COLETANDO DADOS'+'\n'+'=-'*50)
    while True:
        try:
            idade = int(input('\nInforme sua idade.\n\nIdade: '))
            break
        except ValueError:
            print('\n'+'=-'*50+'\n'+' '*40+'OPÇÃO INVÁLIDA'+'\n'+'=-'*50)
    print('\n' + '=-' * 50)
    while True:
        try:
            sexo = str(input('\nInforme seu sexo.\n\nSexo[F/M]: ')).upper()
            if sexo != 'F' and sexo != 'M':
                print('\n' + '=-' * 50 + '\n' + ' ' * 40 + 'OPÇÃO INVÁLIDA' + '\n' + '=-' * 50)
            elif sexo == 'F' or sexo == 'M':
                break
        except sexo != 'F' and sexo != 'M':
            print('\n' + '=-' * 50 + '\n' + ' ' * 40 + 'OPÇÃO INVÁLIDA' + '\n' + '=-' * 50)
    if idade > 18:
        idadeAdulta += 1
    if sexo == 'M':
        quantHomens += 1
    if sexo == 'F' and idade < 20:
        quantMulheres += 1
    print('\n' + '=-' * 50)
    while respContinuar != 'S' and respContinuar != 'N':
        respContinuar = str(input('\nDeseja continuar? [S/N]\n\nResposta: ')).upper()
        if respContinuar != 'S' and respContinuar != 'N':
            print('\n' + '=-' * 50 + '\n' + ' ' * 40 + 'OPÇÃO INVÁLIDA' + '\n' + '=-' * 50)
    if respContinuar == 'N':
        print('\n' + '=-' * 50 + '\n' + ' ' * 38 + 'FIM DA COLETA DADOS' + '\n' + '=-' * 50)
        break
print('\nPessoas maiores de 18 anos: {}\nHomens cadastrados: {}'.format(idadeAdulta, quantHomens))
print('Mulheres com menos de 20 anos: {}\n\n'.format(quantMulheres) + '=-' * 50)