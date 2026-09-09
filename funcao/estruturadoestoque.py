from tabulate import tabulate
from time import sleep

    
def estruturadelista(lista):

    """essa funcao recebe todos os materiais
    que sao registrados e os exibi em uma tabela organizada
    caso nao tenha nenhum material registrado elaa mostra uma menssagem de alerta ao usuario"""
    
    if not lista:

        print("\033[31mNehum material registrado\033[0m")
        print("voltando a tela inicial...")
        sleep(2)
    else:

        print(tabulate(lista, 
                       
                       headers=["MATERIAL", "QUANTIDADE"],

                       tablefmt="pipe"))

    return lista
    

    





    