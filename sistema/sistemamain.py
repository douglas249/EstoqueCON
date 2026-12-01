#------ importação das funcões e importação da biblioteca time para intervalo entre os comandos--------#
from funcao import interface

from funcao import apresentando_banco

from funcao import inserindomaterial

from funcao import criacao_tabelas 

from funcao import consultando

from time import sleep


inserir = inserindomaterial.Inserindo_Material()


consulta = consultando.consulta_ao_banco()

criar = criacao_tabelas.Tabelas()

criar.criar_tabelas()


while True: 
    #----função de cabeçalho da funcao de interface----#


    (interface.cabeçalho("MENU PRINCIPAL"))


    #------funcao que apresenta um menu para o usuario da funcao interface-----# 


    (interface.menu("[ 1 ] Ver estoque [ 2 ] Adicionar material [ 3 ] Retirar material [ 4 ] Sair do estoque"))


    #------uma opcao para o usuario para fazer a escolha que deseja atraves do menu-------#  


    opcao = int
    
    (
        
        input(
            
            'Selecionar opção...:'
            
            )
            
            )

    sleep(0.5)

    #-------a opcao 1 sera responsavel por mostrar os equipamentos que estão registrados e que foram retirados utilizando a funcao estruturadoestoque.estrtura de lista--------#
    if opcao == 1:

        sleep(0.5)

        (
            interface.cabeçalho(
                
                "ESTOQUE DE MATERIAL"
                                
                                )
            
            )


        (
            
            interface.menu(
                
                "[ 1 ] TODOS OS MATERIAS  [ 2 ] NOME E O TIPO DO MATERIAL  [ 3 ] NOME E QUANTIDADE DO MATERIAL" 
                
                )
                
                )


        opcao2 = int(input('Visualizar Material...:'))
        sleep(0.5) 


        #-----dentro da opcao 1 há uma ninhada de condicao para qual material visualizar, recebendo a mesma estruturadodoestoque.estruturadelista------#


        if opcao2 == 1:
            sleep(0.5)

            (
                
                interface.cabeçalho (
                
                "TODOS OS MATERIAS"
                
                )
                
                )

            apresenta = consulta.selecionando_tudo()

            apresentando_banco.estruturadelista(
                
                                                apresenta
                
                )
        #--------para cada if dentro da ninhada recebe a funcao estruradoestoque, cada uma das opcao recebe uma lista que esta no comeco do programa----------# 
        #    
        if opcao2 == 2:

            sleep(0.5)


            (
                interface.cabeçalho (
                    
                    "NOME E TIPO DO MATERIAL"
                                     
                                     )
             
             
             )


            apresenta1 = consulta.selecionando_nome_material()

            
            apresentando_banco.estruturadelista(

                                                apresenta1
                )



        if opcao2 == 3:

            sleep(0.5)

            (
                interface.cabeçalho (

                    
                    "NOME E QUANTIDADE DO MATERIAL"
                    
                    )
                
                )

            apresenta3 = consulta.selecionando_nome_quantidade


            apresentando_banco.estruturadelista(

                                                apresenta3
                )





        
    #---------opcao 2 responsavel para fazer o registro dos materias e que serão colocados dentro das listas---------#

    #-------opcao 2 do programa principal recebe a funcao inserindomaterial.inserindo e recebe o dicionario ao qual recebe a lista e faz a traducao de chaves para nomes-------#

    if opcao == 2:
        
        sleep(0.5)

        interface.cabeçalho(
            
            "ADICIONAR MATERIAL"
            
            )

        lista = [
            
            "nome", "tipo", "quantidade", "data", "responsavel"
            
            ]

        lista1 = []


        for info in lista:
            bb = (

                input

                (
                    
                    f"Digite o(a) {info} do material:"
                 
                 
                 )

                 
                 )

            lista1.append(bb)


            inserir.Inserindo_dados(lista1)

    #-------opcao 3 sera a parte de retirada do material usando a funcao de inserindomaterial.retirada-------#

    #--------ela vai ate o dicionario e retira os equipamentos segundo o nome do material e a quantidade--------#

    if opcao == 3:

        interface.cabeçalho("RETIRANDO MATERIAL")

    
        inserindomaterial.retirada(dicionario)
    
    if opcao == 4:

        break

        
    

            
            





        
 



