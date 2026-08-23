
def estruturadedcionario():
    saco_vermelho = {'sacos vermelhos': 10}
    
    return saco_vermelho


def estruturadedcionario2():
    saco_branco = {'sacos brancos': 10}
    
    return saco_branco



def estruturadedicionario3():
    saco_azul = {'sacos azulius': 10}
    
    return saco_azul

    
    

def estruturadelista():

    saco_azul = estruturadedicionario3()
    saco_branco = estruturadedcionario2()
    saco_vermelho = estruturadedcionario()

    sacos = list()

    sacos.append(saco_azul)
    sacos.append(saco_branco)
    sacos.append(saco_vermelho)

    
    for sacos in sacos:
        for i, (material, quantidade) in enumerate (sacos.items()): 
            print(f'{material:<20} {quantidade:>5}', end = ' | ')
            if (i + 1) % 3 == 0:
                print()
    return sacos
    

    





    