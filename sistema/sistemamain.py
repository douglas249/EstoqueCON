#------ importação das funcões e importação da biblioteca time para intervalo entre os comandos--------#
from fucao import interface

from fucao import apresentando_banco

from rich import print

import requests

import time


requests.post("http://127.0.0.1:8000/tabela_de_estoque/")




while True:
    #----função de cabeçalho da funcao de interface----#
    (interface.cabeçalho("MENU PRINCIPAL"))


        #------funcao que apresenta um menu para o usuario da funcao interface-----# 


    (interface.menu("[ 1 ] Ver estoque [ 2 ] Adicionar material [ 3 ] Retirar material [ 4 ] Sair do estoque"))


        #------uma opcao para o usuario para fazer a escolha que deseja atraves do menu-------#  

    while True:
        try:
            opcao = int(
                    
                    input(
                        
                        'Selecionar opção...:'
                        )
                        )
        except ValueError:
            print("[red]ERRO![/] Digite um número inteiro para selecionar uma das opções.")
        else:
            break

    time.sleep(0.5)

        #-------a opcao 1 sera responsavel por mostrar os equipamentos que estão registrados e que foram retirados utilizando a funcao estruturadoestoque.estrtura de lista--------#
    if opcao == 1:

            time.sleep(0.5)

            (interface.cabeçalho(
                    
                    "ESTOQUE DE MATERIAL"
                                    
                                    )
                
                )


            (interface.menu(
                    
                    "[ 1 ] TODOS OS MATERIAS  [ 2 ] NOME E O TIPO DO MATERIAL  [ 3 ] NOME E QUANTIDADE DO MATERIAL" 
                    
                    )
                    
                    )

            while True:
                try:
                    opcao2 = int(input('Visualizar Material...:'))
                    time.sleep(0.5) 
                except ValueError:
                    print("[RED]ERRO!![/] Digite um número inteiro para selecionar uma das opções.")
                else:
                    break


            #-----dentro da opcao 1 há uma ninhada de condicao para qual material visualizar, recebendo a mesma estruturadodoestoque.estruturadelista------#


            if opcao2 == 1:
                time.sleep(0.5)

                (
                    
                    interface.cabeçalho (
                    
                    "TODOS OS MATERIAS"
                    
                    )
                    
                    )

                try:

                    apresenta = requests.get("http://127.0.0.1:8000/visualizar_estoque/")

                    if apresenta.status_code == 404:

                        print("Nenhum material encontrado")

                    elif apresenta.status_code == 200:

                        apresentando_banco.estruturadelista(
                            
                                                            apresenta
                            
                            )
                except requests.exceptions.ConnectionError:
                    print("Erro ao conectar.")
            #--------para cada if dentro da ninhada recebe a funcao estruradoestoque, cada uma das opcao recebe uma lista que esta no comeco do programa----------# 
            #    
            if opcao2 == 2:

                time.sleep(0.5)


                (interface.cabeçalho(
                        
                        "NOME E TIPO DO MATERIAL"
                                        
                                        )
                
                
                )

                try:
                    apresenta1 = requests.get("http://127.0.0.1:8000/visualizar_nome_tipo_estoque/")

                    if apresenta1.status_code == 404:

                        print("material e tipo do material não encontrado")

                    elif apresenta1.status_code == 200:
                    
                        apresentando_banco.estruturadelista(

                                                            apresenta1
                            )
                except requests.exceptions.ConnectionError:
                                    print("Erro ao conectar.")


            if opcao2 == 3:

                time.sleep(0.5)

                (interface.cabeçalho(

                        
                        "NOME E QUANTIDADE DO MATERIAL"
                        
                        )
                    
                    )
                try:
                    apresenta3 = requests.get("http://127.0.0.1:8000/visualizar_nome_quantidade_estoque/")

                    if apresenta3.status_code == 404:
                        print("material e quantidade não encontrado")
                    elif apresenta3.status_code == 200:
                    

                        apresentando_banco.estruturadelista(

                                                            apresenta3
                           )

                except requests.exceptions.ConnectionError:
                        print("Erro ao conectar.")





            
        #---------opcao 2 responsavel para fazer o registro dos materias e que serão colocados dentro das listas---------#

        #-------opcao 2 do programa principal recebe a funcao inserindomaterial.inserindo e recebe o dicionario ao qual recebe a lista e faz a traducao de chaves para nomes-------#

    if opcao == 2:
            
            time.sleep(0.5)

            interface.cabeçalho(
                
                "ADICIONAR MATERIAL"
                
                )

            variaveis_consulta =[
                
                "nome", "tipo", "quantidade", "preço", "descricao"
                
                ]

            armazernar_variaveis = []


            for info in armazernar_variaveis:
                while True:
                    try:
                        adiciona =(

                            input(
                                
                                f"Digite o(a) {info} do material:"
                            
                            )   
                            )
                    except ValueError:
                        print(f"[RED]ERRO![/] {info} não foi informado corretamente.")
                    else:
                        break

                armazernar_variaveis.append(adiciona)

            
            requests.post("http://127.0.0.1:8000/cadastro_de_material/",
                    json = {armazernar_variaveis})

        #-------opcao 3 sera a parte de retirada do material usando a funcao de inserindomaterial.retirada-------#

        #--------ela vai ate o dicionario e retira os equipamentos segundo o nome do material e a quantidade--------#

    if opcao == 3:

            interface.cabeçalho("VISUALIZANDO PEDIDOS")

            while True:

                pedido = requests.get("http://127.0.0.1:8000/visualizar_pedidos/")

                notificao = pedido.json()

                lista = []

                for pedido in notificao:
                    lista.append(pedido)

                time.sleep(60)
                apresentando_banco.estruturadelista(lista)
    
        
    

            
            





        
 



