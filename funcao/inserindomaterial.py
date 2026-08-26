def inserindo(temporario,temporario1):
    temporario = []
    temporario1 = []
    while True:
        temporario.append(str(input('Nome do material:')))
        temporario.append(int(input('Quantidade do material:')))
        temporario1.append(temporario[:])
        temporario.clear()
        mais_material = str(input('Deseja inserir mais material[NÃO/SIM]?'))
        if mais_material == 'SIMsim':
            temporario.append(str(input('Nome do material:')))
            temporario.append(int(input('Quantidade do material:')))   
            temporario1.append(temporario[:])
            temporario1.insert()
            temporario.clear() 
        else:
            break

        return temporario1

