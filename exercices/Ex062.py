''' Melhore o desafio 061, perguntando para o usuário se ele quer mostrar mais alguns termos. O programa encerra
quando ele disser que quer mostrar 0 termos '''

primeiroTermo = 0
razao = 0
quantidadeTermos = 9
contador = 1
respostaContinuar = 'S'

while True:
    try:
        # Solicita o primeiro termo da progressão aritmética
        primeiroTermo = int(input('\nInforme o primeiro termo da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\n1º Termo: '))
        break  # Se a entrada for um número, sai do loop
    except ValueError:
        # Se a entrada não puder ser convertida para um número inteiro, solicita novamente
        print("\n=============================\n  Insira um número válido.\n=============================")


while True:
    try:
        # Solicita a razão da progressão aritmética
        razao = int(input('\nInforme a razão da \033[92mPROGRESSÃO ARÍTMETICA\033[0m !\n\nRazão: '))
        break  # Se a entrada for um número, sai do loop
    except ValueError:
        # Se a entrada não puder ser convertida para um número inteiro, solicita novamente
        print("\n=============================\n  Insira um número válido.\n=============================")


# Apresenta o resultado do primeiro termo
print('\n=============================\n          RESULTADO          \n=============================')
print('     1º Termo ---> {}'.format(primeiroTermo))


# Loop para continuar a progressão aritmética
while respostaContinuar.upper() == 'S':
    while quantidadeTermos != 0:
        contador += 1
        quantidadeTermos -= 1
        primeiroTermo += razao
        # Apresenta os termos subsequentes da progressão aritmética
        print('     {}º Termo ---> {}'.format(contador, primeiroTermo))
    print('=============================')


    # Pergunta se deseja continuar
    respostaContinuar = str(input('\nDeseja continuar? [\033[92mS\033[0m/\033[91mN\033[0m]: '))


    # Verifica se a resposta é válida
    while respostaContinuar.upper() != 'S' and respostaContinuar.upper() != 'N':
        # Se a resposta não for 'S' nem 'N', solicita novamente
        print('\n=============================\n     Resposta incorreta!\n=============================')
        respostaContinuar = str(input('\nDeseja continuar? [\033[92mS\033[0m/\033[91mN\033[0m]: ')).upper()


    # Loop para continuar a solicitar a quantidade de termos, caso deseje continuar
    while True and respostaContinuar == 'S':
        try:
            # Solicita quantos termos a mais deseja fazer
            quantidadeTermos = int(input('\nQuantos termos a mais\ndeseja fazer?\n\nResposta: '))
            if quantidadeTermos != 0:
                # Se a entrada for um número válido, apresenta o resultado e sai do loop
                print('\n=============================\n          RESULTADO          \n=============================')
                break  # Se a entrada for um número, sai do loop
            else:
                # Se a entrada for zero, solicita novamente
                print("\n=============================\n  Insira um número válido.\n=============================")
        except ValueError:
            # Se a entrada não puder ser convertida para um número inteiro, solicita novamente
            print("\n=============================\n  Insira um número válido.\n=============================")