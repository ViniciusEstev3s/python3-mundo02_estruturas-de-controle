'''A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta e mostre
sua categoria, de acordo com a idade:
- Até 9 anos: MIRIM;
- Até 14 anos: INFANTIL;
- Até 19 anos: JUNIOR;
- Até 20 anos: SENIOR;
- Acima: MASTER.'''

from datetime import date
ano_nasc = int(input('\nInforme o ano de nascimento do atleta.\n\nAno: '))
if date.today().year - ano_nasc <= 9:
    print('\nO atleta pertence a categoria' + '\033[92m MIRIM')
elif date.today().year - ano_nasc > 9 and date.today().year - ano_nasc <= 14:
    print('\nO atleta pertence a categoria' + '\033[92m INFANTIL')
elif date.today().year - ano_nasc > 14 and date.today().year - ano_nasc <= 19:
    print('\nO atleta pertence a categoria' + '\033[92m JUNIOR')
elif date.today().year - ano_nasc > 19 and date.today().year - ano_nasc <= 20:
    print('\nO atleta pertence a categoria' + '\033[92m SENIOR')
else:
    print('\nO atleta pertence a categoria' + '\033[92m MASTER')