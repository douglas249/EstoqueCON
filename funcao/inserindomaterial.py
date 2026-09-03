def inserindo():
    temporario = list()

    temporario1 = list()

    temporario.append(str(input('Nome do material:')))

    temporario.append(int(input('Quantidade do material:')))

    temporario1.append(temporario[:])

    temporario.clear()

    print(f'\033[32;1mO material: {temporario1[0][0].upper()} e a quantidade do material é: {temporario1[0][1]} foram registradas com sucesso!\033[m')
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
    material =str(input('Digite o nome do material que vai ser retirado:'))

    quantidade = int(input('Digite a quantidade do material que será retirado:'))
   
    dicionario[material] -= quantidade
    while True:

        remover_material = str(
            input('Deseja retirar mais material [NÃO/SIM]? ')
        ).upper()

        if remover_material == 'SIM':

            material = str(
                input('Digite o nome do material que vai ser retirado: ')
            )

            quantidade = int(
                input('Digite a quantidade do material que será retirado: ')
            )

            dicionario[material] -= quantidade

            print(f'O material {material} e a quantidade {quantidade} foram retirados com sucesso!')

        else:
            break

    return dicionario



    
   
   
       

