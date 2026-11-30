import conexao_banco

class consulta_ao_banco():

    def __init__(self):


        self.conexao = conexao_banco.conexao_banco()

        self.cursor = self.conexao.cursor()


    def selecionando_tudo(self):



        comando = ("""  


                        SELECT * FROM estoqueCON;


"""
                       )


        self.cursor.execute(comando)


        resultado = self.cursor.fetchall()


        self.conexao.commit()
        

        return resultado




    def selecionando_nome_material(self):


        


        comando = (""" 

                        SELECT nome_do_material, tipo_de_material FROM estoqueCON;



"""
                        )

        self.cursor.execute(comando)


        resultado = self.cursor.fetchall()    

        
        self.conexao.commit()


        return resultado



    def selecionando_nome_quantidade(self):


        comando = ("""    

                SELECT nome_do_material, quantidade_do_material; 


      """)

        self.cursor.execute(comando)


        resultado = self.cursor.fetchall()


        self.conexao.commit()

        return resultado
    
