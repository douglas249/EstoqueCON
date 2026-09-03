#importação da função de interface#
from funcao import interface
from funcao import estruturadoestoque
from funcao import inserindomaterial
from time import sleep

#funções de interface para visualizar uma tela#
lista = list()

lista1 = list()

lista2 = list()

dicionario = {}

while True:
    (interface.cabeçalho("MENU PRINCIPAL"))

    (interface.menu("[ 1 ] Ver estoque [ 2 ] Adicionar material [ 3 ] Retirar material [ 4 ] Sair do estoque"))

    opcao = int(input('Selecionar opção...:'))
    sleep(1)

    if opcao == 1:
        sleep(1)

        (interface.cabeçalho("ESTOQUE DE MATERIAL"))

        (interface.menu("[ 1 ] MATERIAL DE SACOS  [ 2 ] LUVAS AMARELAS  [ 3 ] BONBONAS DE CLORO" ))

        opcao2 = int(input('Visualizar Material...:'))
        sleep(1)
        if opcao2 == 1:
            sleep(1)

            (interface.cabeçalho ("MATERIAL DE SACOS"))

            estruturadoestoque.estruturadelista(lista)

        if opcao2 == 2:
            sleep(1)

            (interface.cabeçalho ("MATERIAL DE LUVAS AMARELAS"))
            
            estruturadoestoque.estruturadelista(lista1)

        if opcao2 == 3:
            sleep(1)

            (interface.cabeçalho ("MATERIAL DE LUVAS AMARELAS"))
                        
            estruturadoestoque.estruturadelista(lista2)
        

    if opcao == 2:
        sleep(1)

        interface.cabeçalho("ADICIONAR MATERIAL")
          
        tipo = str(input('Qual material voce irá adionar [SACOS/LUVAS/BONBONAS DE CLORO]?')).upper()

        if tipo == 'LUVAS':

         lista1 = inserindomaterial.inserindo()

         dicionario = dict(lista1)

        if tipo == 'SACOS':

            lista = inserindomaterial.inserindo()

            dicionario = dict(lista)

            if tipo == 'BONBONAS' or 'BONBONAS DE CLORO':

                 lista = inserindomaterial.inserindo(lista2)
                
                 dicionario = dict(lista2)

        
    if opcao == 3:

        interface.cabeçalho("RETIRANDO MATERIAL")

        dicionario = inserindomaterial.retirada(dicionario)

        
        break   

            
            





        
 



