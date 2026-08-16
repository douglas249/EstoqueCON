#fiz um simples cabeçalho para o titulo do  estoque#
def cabeçalho(ESTOQUE):
    print('-' * 90)
    print(ESTOQUE.center(90))
    print('-' * 90)


#fiz um espaçamento entre os titulos que serão apresentados#
def espaco(t1, t2, t3):
    print(t1.center(15), t2.center(15), t3.center(15))

#fiz um  menu de seleção para o usuario escolher#
def menu(titulo):
      print(' [ 1 ] Ver estoque [ 2 ] Adicionar material [ 3 ] Retirar material [ 4 ] Sair do estoque')
      return titulo
   


            
        
