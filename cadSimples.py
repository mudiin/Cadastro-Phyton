#PROJETO CADASTRO DE DADOS
print('='.center(70 , "="))
print('Seja Bem-Vindo a central de usuário!!'.center(70, "="))
print('='.center(70 , "="))
print('\n')

while True:

    print('SELECIONE UMA OPÇÃO'.center(70, '='))
    print('\n')
    print('1 - Cadastrar Usuario'.center(70))
    print('2 - Usuario Cadastrado'.center(70))
    print('3 - Alterar Cadastro'.center(70))
    print('4 - Finalizar'.center(70))

    opcao = str(input(''))

    if opcao == '1' :

        nome = str(input('Digite seu nome: \n'))
        
        #RECEBER A IDADE E VERIFICAR SE É VALIDA
        while True: 
           
            try: 
                
                idade = int(input('Digite sua idade: \n'))

                if idade <0 or idade > 150:
                    
                    print('\n')
                    print('Digite uma idade valida!'.center(70, '='))

                    continue

                else: 

                    break
                
            except ValueError:
               
                print('\n')
                print('Digite apenas números!'.center(70, '='))

        while True: 
            
            sexo = str(input('Qual seu sexo?\n1 - Masculino\n2 - Feminino\n3 - outro\n'))

            sexo = sexo.upper()
            
            #VERIFICAÇÃO DA ESCOLHA DO SEXO, PODE SER PELO NUMERO DA OPÇÃO OU ESCREVENDO ELA

            if sexo == '1' or sexo == 'MASCULINO':

                sexo = 'Masculino'

                break

            elif sexo == '2' or sexo == 'FEMININO':

                sexo = 'Feminino'

                break

            elif sexo == '3' or sexo == 'OUTRO':

                sexo = 'Outro'

                break

            else:

                print('\n')
                print('Selecione uma opção valida!!'.center(70, '='))

                continue

        print('\n')
        print('Cadastro Finalizado!'.center(70 , '='))
        print('\n')
        
    elif opcao == '2' :

        while True:

            try:

                print(f'Nome: {nome}')
                print(F'Idade: {idade}')
                print(f'Sexo: {sexo}')

                break

            except NameError:

                print('Nenhum cadastro encontrado!'.center(70 , '='))
                print('\n')

                break

    elif opcao == '3' :

        while True:

            try: 
                print(nome)
                print(idade)
                print(sexo)

                print('Selecione o dado que deseja alterar'.center(70, '='))
                
                print('\n\n')

                print('1 - Nome'.center(70))
                print('2 - Idade'.center(70,))
                print('3 - Sexo'.center(70,))
                
                dado = str(input(''))

                dado = dado.upper()

                if dado == '1' or dado == 'NOME' :

                    nome = str(input('Novo nome: '))

                    print('\n')
                    print('Nome alterado com sucesso!'.center(70, '='))

                    break
                    

                if dado == '2' or dado == 'IDADE' :

                    while True: 
           
                        try: 
                
                            idade = int(input('Digite sua idade: \n'))

                            if idade <0 or idade > 150:
                                
                                print('\nDigite uma idade valida!\n'.center(30, '='))

                                continue

                            else: 

                                break
                            
                        except ValueError:
                        
                            print('Digite apenas números!\n')

                        
                    print('\n')
                    print('Idade alterada com sucesso'.center(70, '='))

                    break

                if dado == '3' or dado == 'SEXO':  

                    while True: 
                        
                        sexo = str(input('Qual seu sexo?\n1 - Masculino\n2 - Feminino\n3 - outro\n'))

                        sexo = sexo.upper()
            
                    #VERIFICAÇÃO DA ESCOLHA DO SEXO, PODE SER PELO NUMERO DA OPÇÃO OU ESCREVENDO ELA

                        if sexo == '1' or sexo == 'MASCULINO':

                            sexo = 'Masculino'

                            break

                        elif sexo == '2' or sexo == 'FEMININO':

                            sexo = 'Feminino'

                            break

                        elif sexo == '3' or sexo == 'OUTRO':

                            sexo = 'Outro'

                            break

                        else:

                            print('Selecione uma opção valida!!')

                            continue

                    print('\n')
                    print('Sexo alterado com sucesso!!'.center(70, '='))

                    break

            except NameError:

                print('Nenhum cadastro encontrado!!'.center(70, '='))
                print('\n')
                break

    elif opcao == '4':

        print('\n') 
        print('Programa finalizado!'.center(70, '='))

        break

    else:

        print('\n')
        print('Selecione uma opção valida!'.center(70, '='))



        continue
print("Ola")






