def inserindo():
    """essa funcao é reposnavel pelo cadastro de material,
    ela recebe os materiais e guarda nas listas temporarias
    tambem registra o nome do repsonsavel pelo registro do material. 
    ela tambem leva um laço caso o usuario deseje colocar mais material no registro
    """

    temporario = list()

    temporario1 = list()

    temporario.append(str(input('Nome do material:')))

    temporario.append(int(input('Quantidade do material:')))

    nome_do_reponsavel = str(input('Nome do resposanvel pelo registro do material:'))

    temporario1.append(temporario[:])

    temporario.clear()

    print(f'\033[32;1mO material: {temporario1[0][0].upper()} e a quantidade do material é: {temporario1[0][1]} foram registradas com sucesso!\033[m')
    print(f'Responsavel pelo registro do material: {nome_do_reponsavel}')

    while True:
         
         mais_material = str(input('Deseja inserir mais material [NÃO/SIM]?')).upper()

         if mais_material == 'SIM' :

            temporario.append(str(input('Nome do material:')))

            temporario.append(int(input('Quantidade do material:')))

            temporario1.append(temporario[:])

            temporario.clear()

         else:

            break
         
    return temporario1




def retirada(dicionario):
    """"essa funcao é reposnavel pela retirada do material
    inves de uma lista, ela recebe um dicionario
     ao qual faz a traducao de chaves para nomes que fica mais facil para a retirada segundo o nome do material
    ela tambem leva um laço caso o usuario queira retirar mais material do estoque
    """

    material =str(input('Digite o nome do material que vai ser retirado:'))


    quantidade = int(input('Digite a quantidade do material que será retirado:'))

   
    dicionario[material] -= quantidade
    while True:

        remover_material = str(input('Deseja retirar mais material [NÃO/SIM]? ')).upper()


        if remover_material == 'SIM':


            material = str(input('Digite o nome do material que vai ser retirado: '))


            quantidade = int(input('Digite a quantidade do material que será retirado: '))

            nome_do_reponsavel = str(input('Nome do resposanvel pela retirada do material:'))


            dicionario[material] -= quantidade


            print(f'O material {material} e a quantidade {quantidade} foram retirados com sucesso!')
            print(f'Resposanvel pela retirada do material: {nome_do_reponsavel}')


        else:
            break

    return dicionario



    
   
   
       

