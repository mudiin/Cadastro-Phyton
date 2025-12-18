valor = total = barato = n = 0

while True:

    produto = str(input('Digite o produto comprado: \n'))

    while True: #recebe o valor e verifica se é um int

        preco = (input('Digite o valor do produto: \n'))

        try:
         
       
            valor = int(preco)

            break

        except ValueError:

            print('Digite um valor valido')
            
            continue

    if total == 0:

        barato = valor

        nome = str(produto)


    total += valor

    if valor > 1000 :

        n += 1

    if barato > valor:

        nome = str(produto)

    while True: 
        
        esc = str(input('Desja continuar a lista? (S/N)\n'))

        esc = esc.upper()
    
        if esc == 'S'or esc == 'N':

            break

        else:

            continue

    if esc == 'S':

        continue
    
    else: 
        
        break


print(f'Lista Finalizada!!\n\nO valor total da compra foi de: R${total}\nO numero de produtos com valor acima dos R$1000.00 foi de: {n}\nO produto mais barato foi: {nome}')
        


