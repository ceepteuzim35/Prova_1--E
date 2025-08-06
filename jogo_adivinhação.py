print("Matheus Batista Lemes")
print("Prova de Introdução a Programação")


import random
import os 
erros=0
sorteado=random.randrange(0,100)
jogador=int(input('digite seu numero !   '))
while(sorteado!=jogador):
    os.system('cls')
    if(sorteado>jogador):
        print('ERRO, o número é maior')
    elif(sorteado<jogador):
        print("ERRO, o número é menor")
    erros+=1
    jogador=int(input('digite seu numero:     '))
print('numero' + str(jogador) + ', voce acertou em:' + str(erros+1) + '  ')
