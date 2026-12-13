''' Desenvolva um programa que leia o primeiro termo e a razão de uma PA (Progressão Arítmetica). No final,
mostre os 10 primeiros termos dessa progressão. '''

# PRIMEIRA SOLUÇÃO:

n = int(input('\nInforme o primeiro termo da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\n1º Termo: '))
razao = int(input('\nInforme a razão da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\nRazão: '))
pa = n
print('\n=============================\n          RESULTADO          \n=============================')
print('     1º Termo ---> {}'.format(n))
for c in range (2,11):
    pa += razao
    print('     {}º Termo ---> {}'.format(c, pa))
print('=============================')
# SEGUNDA SOLUÇÃO
'''
n = int(input('\nInforme o primeiro termo da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\n1º Termo: '))
razao = int(input('\nInforme a razão da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\nRazão: '))
decimo = n + (10-1) * razao
i = 0
print('\n')

for c in range (n, decimo + razao, razao):
    i += 1
    print('{}º Termo ---> {}'.format(i, c))
    
'''
