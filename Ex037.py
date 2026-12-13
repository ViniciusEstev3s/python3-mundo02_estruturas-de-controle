'''Escreva um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão:
• 1 para Binário
• 2 para Octal
• 3 para Hexadecimal
'''

n = int(input('\nEscreva um número inteiro qualquer e escolha a base de conversão:\n\nNúmero: '))
print('\n\033[94m(1) \033[0m- Binário')
escolha = int(input('\033[94m(2) \033[0m- Octal\n\033[94m(3) \033[0m- Hexadecimal\n\nNº Base de Conversão: '))
if escolha == 1:
    print('\nO número {}, de base decimal, quando convertido para binário, passa a ser {}'.format(n, bin(n)[2:]))
elif escolha == 2:
    print('\nO número {}, de base decimal, quando convertido para octal, passa a ser {}'.format(n, oct(n)[2:]))
elif escolha == 3:
    print('\nO número {}, de base decimal, quando convertido para hexadecimal, passa a ser {}'.format(n, hex(n)[2:]))
else:
    print('\nOpção \033[91mINCORRETA\033[0m! Tente novamente.')