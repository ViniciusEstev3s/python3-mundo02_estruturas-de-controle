''' Crie um programa que leia dois valores e mostre um menu na tela:
[1] Somar;
[2] Multiplicar;
[3] Maior;
[4] Novos Números;
[5] Sair do Programa.
Seu programa deverá realizar a operação solicitada em cada caso. '''

escolha = 0
while escolha != 5:
    print('\n\n=================================================================================')
    v1 = float(input('\nDigite 2 valores e escolha uma opção no \033[92mMENU\033[0m.\n\n1º Valor: '))
    v2 = float(input('2º Valor: '))
    print('\n__----~~~~~~~~~~~~~~~----__\n\033[92m   [1]\033[0m Somar\n\033[92m   [2]\033[0m Multiplicar')
    print('\033[92m   [3]\033[0m Maior\n\033[92m   [4]\033[0m Novos Números\n\033[92m   [5]\033[0m Sair do Programa')
    print('~~----_______________----~~')
    escolha = int(input('\nResposta: '))
    if escolha not in [1, 2, 3, 4, 5]:
        print('\n\033[91mOPÇÃO INVÁLIDA\033[0m')
    elif escolha == 1:
        print('\nA soma entre {} e {}, resultou em {}!'.format(v1, v2, v1 + v2))
    elif escolha == 2:
        print('\nA multiplicação entre {} e {}, resultou em {}!'.format(v1, v2, v1 * v2))
    elif escolha == 3:
        if v1 > v2:
            print('\n{} é o maior número!'.format(v1))
        else:
            print('\n{} é o maior número!'.format(v2))
    print('\n=================================================================================')