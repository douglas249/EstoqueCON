from tabulate import tabulate
from time import sleep

    
def estruturadelista(lista):
    
    if not lista:

        print("\033[31mNehum material registrado\033[0m")
        print("voltando a tela inicial...")
        sleep(2)
    else:

        print(tabulate(lista, 
                       
                       headers=["MATERIAL", "QUANTIDADE"],

                       tablefmt="pipe"))

    return lista
    

    





    