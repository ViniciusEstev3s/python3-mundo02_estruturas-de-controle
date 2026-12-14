'''Refaça o DESAFIO 035 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:
- Equilátero:
Todos lados iguais;
- Isósceles:
Dois lados iguais;
- Escaleno:
Todos lados diferentes.'''

reta_1 = float(input('\nInforme o comprimento(m) de 3 retas, diremos qual triângulo é possível formar.\n\nReta 1: '))
reta_2 = float(input('\nReta 2: '))
reta_3 = float(input('\nReta 3: '))
if (reta_1 + reta_2) > reta_3 and (reta_2 + reta_3) > reta_1 and (reta_1 + reta_3) > reta_2 :
    print('\nÉ possível formar um Triângulo.')
    if reta_1 == reta_2 == reta_3:
        print('\nO triângulo é \033[92mEQUILÁTERO \033[0m!')
    elif reta_1 != reta_2 != reta_3 and reta_1 != reta_3:
        print('\nO triângulo é \033[92mESCALENO \033[0m!')
    else:
        print('\nO triângulo é \033[92mISÓSCELES \033[0m!')
else:
    print('\nNão é possível formar um triângulo.')