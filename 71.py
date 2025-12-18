import math

sac = n1 = n2 = n3 = n4 = 0

sac = int(input('quanto deseja sacar?'))
n4 = int(sac)
if sac > 50: 

    n1 = sac / 50 
    n4 = sac%50 
    math.floor(n4)
    print(f'notas de 50: {math.floor(n1):.0f}')

if n4 > 20:

    n2 = n4 / 20

    n4 = n4 % 20

    print(f'notas de 20: {math.floor(n2):.0f}')

if n4 > 10:

    n3 = n4 / 10

    n4 = n4 % 10

    print(f'notas de 10: {math.floor(n3):.0f}')

if n4 > 0:

    n2 = n4 / 1

    print(f'notas de 1: {math.floor(n2):.0f}')