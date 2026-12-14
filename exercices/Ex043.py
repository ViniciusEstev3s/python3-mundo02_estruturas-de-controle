'''Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo
com a tabela abaixo:
- Abaixo de 18.5:
Abaixo do peso.
- Entre 18.5 e 25:
Peso ideal.
- 25 até 30:
Sobrepeso.
- 30 até 40:
Obesidade.
- Acima de 40:
Obesidade mórbita.'''

massa = float(input('\nInforme sua massa' + '\033[92m(kg)' + '\033[0m corporal.\n\nMassa' + '\033[92m(kg)''\033[0m: '))
altura = float(input('\nInforme sua altura' + '\033[92m(m).' '\n\n\033[0mAltura' + '\033[92m(m)' + '\033[0m: '))
imc = massa / (altura ** 2)

if imc < 18.5:
    print('\nVocê está abaixo do peso!\nSeu IMC é de {:.2f}'.format(imc))
elif imc >= 18.5 and imc < 25:
    print('\nVocê está com o peso ideal!\nSeu IMC é de {:.2f}'.format(imc))
elif imc >= 25 and imc < 30:
    print('\nVocê está com sobrepeso!\nSeu IMC é de {:.2f}'.format(imc))
elif imc >= 30 and imc <= 40:
    print('\nVocê está com obesidade!\nSeu IMC é de {:.2f}'.format(imc))
else:
    print('\nVocê está com obesidade mórbita!\nSeu IMC é de {:.2f}'.format(imc))