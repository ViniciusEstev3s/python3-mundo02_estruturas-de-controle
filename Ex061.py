''' Refaça o DESAFIO 051 , lendo o primeiro termo e a razão de uma PA(Progressão Aritmética), mostrando os 10
primeiros termos da progressão usando a estrutura while '''

c = 1
n = int(input('\nInforme o primeiro termo da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\n1º Termo: '))
razao = int(input('\nInforme a razão da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\nRazão: '))
print('\n=============================\n          RESULTADO          \n=============================')
print('     1º Termo ---> {}'.format(n))

while c != 10:
    c += 1
    n += razao
    print('     {}º Termo ---> {}'.format(c, n))
print('=============================')