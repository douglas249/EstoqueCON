from tabulate import tabulate
from funcao import inserindomaterial

    
def estruturadelista():

    lista = (inserindomaterial.inserindo("temporario", "temporario1"))

    if not lista:
        print("Nehum material registrado")
    else:
        print(tabulate(lista, 
                       headers=["MATERIAL", "QUANTIDADE"],
                       tablefmt="pipe"))

    return lista
    

    





    