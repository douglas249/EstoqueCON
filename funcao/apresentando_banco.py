import tabulate

from rich.panel import Panel

    
def estruturadelista(selecao):

    quantidade_de_consulta = selecao
         



    if quantidade_de_consulta in (

         
         "nome_do_material", "tipo_do_material", "quantidade_do_material", "dataderegistro", "responsavl_pelo_registro"
         
         
         ) >= 5:


        mostra = tabulate (
             
             selecao,
                        headers = ["NOME", "MATERIAL", "QUANTIDADE", "DATA", "RESPONSAVEL"]
                        
                        ,

                        tablefmt = "grid")
        

        apresentando = Panel(
             
             mostra, title = "ESTOQUE", style = "white", border_style = "blue"


             )
        
        
        print(
             
             apresentando
             
             )



    elif quantidade_de_consulta in (
         
         "nome_do_material", "quantidade_do_material"
         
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
             
             "nome_do_material", "tipo_de_material"
             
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
                       



    



    





    