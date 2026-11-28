#------ importação das funcões e importação da biblioteca time para intervalo entre os comandos--------#
from funcao import interface
from funcao import estruturadoestoque
from funcao import inserindomaterial
from time import sleep


#--------listas para o recebimento dos equipamentos que serão registrados atraves da função inserindomaterial.inserindo-------------#


lista = list()

lista1 = list()

lista2 = list()
#--------um dicionario a qual recebe as listas e transforma as chaves em nomes----------#

dicionario = {}
#----------------um laço de repetição para repetir o codigo para dar continuidade para o usuario----------------------#

while True: 
    #----função de cabeçalho da funcao de interface----#

    (interface.cabeçalho("MENU PRINCIPAL"))
    #------funcao que apresenta um menu para o usuario da funcao interface-----# 

    (interface.menu("[ 1 ] Ver estoque [ 2 ] Adicionar material [ 3 ] Retirar material [ 4 ] Sair do estoque"))
    #------uma opcao para o usuario para fazer a escolha que deseja atraves do menu-------#  

    opcao = int(input('Selecionar opção...:'))
    sleep(0.5)

    #-------a opcao 1 sera responsavel por mostrar os equipamentos que estão registrados e que foram retirados utilizando a funcao estruturadoestoque.estrtura de lista--------#
    if opcao == 1:

        sleep(0.5)

        (interface.cabeçalho("ESTOQUE DE MATERIAL"))

        (interface.menu("[ 1 ] MATERIAL DE SACOS  [ 2 ] LUVAS AMARELAS  [ 3 ] BONBONAS DE CLORO" ))

        opcao2 = int(input('Visualizar Material...:'))
        sleep(0.5)
        #-----dentro da opcao 1 há uma ninhada de condicao para qual material visualizar, recebendo a mesma estruturadodoestoque.estruturadelista------#

        if opcao2 == 1:
            sleep(0.5)

            (interface.cabeçalho ("MATERIAL DE SACOS"))

            estruturadoestoque.estruturadelista(lista)
        #--------para cada if dentro da ninhada recebe a funcao estruradoestoque, cada uma das opcao recebe uma lista que esta no comeco do programa----------# 
        #    
        if opcao2 == 2:
            sleep(0.5)

            (interface.cabeçalho ("MATERIAL DE LUVAS AMARELAS"))
            
            estruturadoestoque.estruturadelista(lista1)

        if opcao2 == 3:
            sleep(0.5)

            (interface.cabeçalho ("BONDONAS DE CLORO"))
                        
            estruturadoestoque.estruturadelista(lista2)
        
    #---------opcao 2 responsavel para fazer o registro dos materias e que serão colocados dentro das listas---------#

    #-------opcao 2 do programa principal recebe a funcao inserindomaterial.inserindo e recebe o dicionario ao qual recebe a lista e faz a traducao de chaves para nomes-------#

    if opcao == 2:
        sleep(0.5)

        interface.cabeçalho("ADICIONAR MATERIAL")
          
        tipo = str(input('Qual material voce irá adionar [SACOS/LUVAS/BONBONAS DE CLORO]?')).upper()

        if tipo == 'LUVAS':

         lista1 = inserindomaterial.inserindo()

         dicionario = dict(lista1)

        if tipo == 'SACOS':

            lista = inserindomaterial.inserindo()

            dicionario = dict(lista)

            if tipo == 'BONBONAS' or tipo == 'BONBONAS DE CLORO':

                 lista2 = inserindomaterial.inserindo()
                
                 dicionario = dict(lista2)

    #-------opcao 3 sera a parte de retirada do material usando a funcao de inserindomaterial.retirada-------#

    #--------ela vai ate o dicionario e retira os equipamentos segundo o nome do material e a quantidade--------#

    if opcao == 3:

        interface.cabeçalho("RETIRANDO MATERIAL")

    
        inserindomaterial.retirada(dicionario)
    
    if opcao == 4:
        break

        
    

            
            





        
 



