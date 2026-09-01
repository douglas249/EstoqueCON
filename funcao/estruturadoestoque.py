from tabulate import tabulate


    
def estruturadelista(lista):
    
    if not lista:
        print("Nehum material registrado")
    else:
        print(tabulate(lista, 
                       headers=["MATERIAL", "QUANTIDADE"],
                       tablefmt="pipe"))

    return lista
    

    





    