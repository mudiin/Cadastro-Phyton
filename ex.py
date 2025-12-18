# ex 66 #
#n = c = s = 0
#
#print('digite numeros, ao final será mostrado quantos números foram digitados e a soma deles!')
#
#while True:
#
#   n = int(input('digite um numero: '))
#
#   if n == 999:
#        
#        break
#
#    c += 1
#
#    s += n
#
#print(f'Programa finalizado!!\n números digitados: {c}\n soma dos valores: {s}') 

#ex 67

#n = t = r = 0

#print('Digite um numero e será apresentado sua tabuada! Para finalizar o programa digite um valor negativo!')

#while True:

   #n = int(input('digite um numero: '))

   # if n < 0:
       
    #    break

    #for t in range (1 , 11):

   #   r = n * t

    #  print(f'{n} X {t} = {r}')

#print('programa encerrado!!')
          
#

#import random


#n = c = r =  0

#print('Bem-Vindo ao Par ou Impar!\n\n')

#while True:

 #   jogo = random.randint(1,10)
#
 #   ec = int(input('Escolha seu lado:\n 1 - Par\n 2 - Impar?\n'))
#
 #   if ec  == 1:
#
 #       n = int(input('Você escolheu PAR!\nAgora digite um numero para jogar: '))
#
 #     if r == 0:
#
 #           print('PARABENS!! Você ganhou!\n...........\nNova Rodada')
#
 #           c += 1
#
 #       else:
#
 #           print('Você PERDEU! :(\n......\nFIM DE JOGO!\n')
  #          
   #         break
#
 #   elif ec  == 2:
#
 #       n = int(input('Você escolheu IMPAR!\nAgora digite um numero para jogar: '))
#
 #       r = (n + jogo) % 2
#
 #       if r == 1:
#
 #           print('PARABENS!! Você ganhou!\n...........\nNova Rodada')
#
 #           c += 1
#
 #       else:
#
 #           print('Você PERDEU! :(\n......\nFIM DE JOGO!\n')
#
 #           break
#
#
 #           
#
 #   else:
  #          
   #     print('escolha uma opção valida!')

    
    

#print(f'Você teve um total de {c} vitórias consecutivas. PARABENS!!')

h = m = ch = cm = 0

print('SEJA BEM VINDO AO PROGRAMA DE CADASTROS!\n\n')

while True:

    sexo = str(input('digite o sexo: H/M \n'))
    sexo = sexo.upper()

    if sexo == 'H' :
       
        h += 1

        idade = int(input('Digite a idade:\n'))

        if idade > 18 :
            
            ch += 1
        
        cont = str(input('Você deseja continuar cadastrando? S/N\n'))

        cont = cont.upper()

        if cont == 'S' :

            print('\n....................\n')

        else:

            break

    elif sexo == 'M' :

        m += 1 

        idade = int(input('Digite a idade:\n'))

        if idade < 20:

            cm += 1

        if idade > 18:
            
            ch += 1

        
        cont = str(input('Você deseja continuar cadastrando? S/N\n'))

        cont = cont.upper()

        if cont == 'S' :

            print('....................\n')

        else:
            
            break
     

    else :

        print('Digite apenas M ou H !\n.....\n')

        continue


   
print('CADASTROS FINALIZADOS!!')
print(f'Pessoas com +18 anos : {ch}')
print(f'Homens cadastrados: {h}')
print(f'Mulheres com - de 20 anos: {cm}')

