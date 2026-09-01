#importação da função de interface#
from funcao import interface
from funcao import estruturadoestoque
from funcao import inserindomaterial

#funções de interface para visualizar uma tela#

lista = list()
dicionario = {}

while True:
    (interface.cabeçalho("MENU PRINCIPAL"))

    (interface.menu("[ 1 ] Ver estoque [ 2 ] Adicionar material [ 3 ] Retirar material [ 4 ] Sair do estoque"))

    opcao = int(input('Selecionar opção...:'))

    if opcao == 1:

        (interface.cabeçalho("ESTOQUE DE MATERIAL"))

        (interface.menu("[ 1 ] MATERIAL DE SACOS  [ 2 ] LUVAS AMARELAS  [ 3 ] BONBONAS DE CLORO" ))

        opcao2 = int(input('Visualizar Material...:'))

        if opcao2 == 1:

            (interface.cabeçalho ("MATERIAL DE SACOS"))

            estruturadoestoque.estruturadelista(lista)

    if opcao == 2:

        interface.cabeçalho("ADICIONAR MATERIAL")

        lista = inserindomaterial.inserindo()

        dicionario = dict(lista)
        
    if opcao == 3:

        interface.cabeçalho("RETIRANDO MATERIAL")

        dicionario = inserindomaterial.retirada(dicionario)

        
        break   

            
            





        
 



