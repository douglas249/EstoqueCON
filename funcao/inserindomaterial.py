import conexao_banco


class Inserindo_Material():


        def __init__(self, nome_do_material, tipo_de_material, 
                 quantidade_do_material, dataderegistro,responsavel_pelo_registro): 

                
                self.conecta_ao_banco = conexao_banco.conexao_banco()

                self.nome = nome_do_material

                self.tipo_material = tipo_de_material

                self.quantidade = quantidade_do_material

                self.data = dataderegistro

                self.responsavel = responsavel_pelo_registro

                self.cursor = self.conecta_ao_banco.cursor()



        def Inserindo_dados(self):

             

            comando = ("""  

                        INSERT INTO estoque (
                        

                        nome_do_material, tipo_de_material, quantidade_do_material, 
                        
                        dataderegistro, responsavel_pelo_registro
                        

                        )

                        VALUES

                        (%s, %s, %s, %s, %s);""" , 
                        
                        ( 

                            self.nome,
                            self.tipo_material,
                            self.quantidade,
                            self.data,
                            self.responsavel

                               
                        ))

            conteudo = (self.nome,self.tipo_material,self.quantidade,self.data,self.responsavel)

            self.cursor.execute(comando,conteudo)

            self.conecta_ao_banco.commit()
            self.cursor.close()


        def __str__(self):
               return 'Regitros efetuados com sucesso!'
        
                
                

             

   
       

