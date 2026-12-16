import tabulate

from rich.panel import Panel

    
def estruturadelista(selecao):

    quantidade_de_consulta = selecao
         



    if quantidade_de_consulta in (

         
         "nome", "tipo", "quantidade", "preco", "descricao"
         
         
         ) >= 5:


        mostra = tabulate (
             
             selecao,
                        headers = ["NOME", "MATERIAL", "QUANTIDADE", "PRECO", "DESCRICÃO"]
                        
                        ,

                        tablefmt = "grid")
        

        apresentando = Panel(
             
             mostra, title = "ESTOQUE", style = "white", border_style = "blue"


             )
        
        
        print(
             
             apresentando
             
             )



    elif quantidade_de_consulta in (
         
         "nome", "quantidade"
         
         ):
            

            mostra1 = tabulate (
                 
                 selecao,
                                   
                                   headers = ["NOME", "QUANTIDADE"]
                                   
                                   ,

                                   tablefmt = "grid")
            
            apresentando1 = Panel(
                 
                 mostra1, title = "ESTOQUE", style = "white", border_style = "blue"      
                
                 )
            
            print(
                 
                 apresentando1
                 
                 )


    elif quantidade_de_consulta in (
             
             "nome", "tipo"
             
             ):
                
    
                mostra2 = tabulate (
                     
                     selecao,
                                       
                                       headers = ["NOME", "MATERIAL"]
                                       
                                       ,
    
                                       tablefmt = "grid")
                
                apresentando2 = Panel(
                     
                     mostra2, title = "ESTOQUE", style = "white", border_style = "blue"      
                    
                     )
                
                print(
                     
                     apresentando2
                     
                     )
                       



    



    





    