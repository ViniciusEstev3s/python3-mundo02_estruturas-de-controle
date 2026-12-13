''' Melhore o desafio 028 onde o computador vai pensar em um número entre 0 e 10. Só que agora o jogador vai tentar
advinhar até acertar, mostrando no final quantos palpites foram necessários para vencer '''

from random import randrange

num_sorteado = 1
n = 0
palpites = 0

while num_sorteado != n:
    print('\n\033[0m==============================================================================================')
    num_sorteado = randrange(6) #Sorteia um número de 0 à 5, também é viável o uso do "radint(0,5)"
    n = int(input('\nO programa irá sortear um número de "0 à 5". Caso coincidente ao seu, você ganhou!\n\nNúmero: '))
    palpites += 1
    if num_sorteado != n:
        print('\nO número sorteado foi \033[92m{}\033[0m, você perdeu!\n\n\033[91mDERROTA'.format(num_sorteado))

    else:
        print('\nO número sorteado foi \033[92m{}\033[0m, você ganhou! Reinvidique seu prêmio.'.format(num_sorteado))
        print('\n\033[92mVITÓRIA')
    print('\n\033[0m==============================================================================================\n\n')
print('\nPara ganhar o sorteio, você fez \033[92m{}\033[0m palpites!'.format(palpites))