'''Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final,
de acordo com a média atingida:

- Média abaixo de 5.0:
REPROVADO.

- Média entre 5.0 e 6.9:
RECUPERAÇÃO.

- Média 7.0 ou superior:
APROVADO.'''

nota_1 = float(input('\nInforme a primeira nota do aluno:\n\n1ª Nota: '))
nota_2 = float(input('\nInforme a segunda nota do aluno:\n\n2ª Nota: '))
media = (nota_1 + nota_2) / 2
if media < 5:
    print('\nO aluno foi' + '\033[91m REPROVADO')
elif media > 5 and media < 6.9:
    print('\nO aluno está de' + '\033[93m RECUPERAÇÃO')
else:
    print('\nO aluno foi' + '\033[92m APROVADO')