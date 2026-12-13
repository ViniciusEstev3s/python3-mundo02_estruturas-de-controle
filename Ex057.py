''' Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores "M" e "F". Caso esteja errado, peça a
digitação novamente até ter um valor correto '''

sexo = 'z'
while sexo != 'M' and sexo != 'F':
    sexo = str(input('Informe seu sexo(M/F): ')).upper()
    if sexo != 'M' and sexo != 'F':
        print('\nOpção inválida, tente novamente! Por favor,', end=' ')
if sexo == 'M':
    print('\nDados coletados, seu sexo é \033[92mMasculino\033[0m.')
else:
    print('\nDados coletados, seu sexo é \033[92mFeminino\033[0m.')