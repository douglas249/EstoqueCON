#todas as funções de interface estão aqui. são funções simples apenas para dar um visual ao usuario 
from rich import print



def cabeçalho(titulo):
    """funcao para exibir um cabeçaljo"""

    print('-' * 90)

    print(f'[blue]{titulo}[/]'.center(90))

    print('-' * 90)
    


#fiz um  menu de seleção para o usuario escolher#
def menu(msg):
    """funcao para exibir um menu de seleção ou qual quer outra menssagem passada no parametro"""

    print('-' * 90)

    print(f'[white]{msg}[/]'.center(90))

    return msg

      
    
     
      
      
   


            
        
