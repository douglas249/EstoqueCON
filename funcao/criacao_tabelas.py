from funcao import conexao_banco

class Tabelas():
    def __init__(self):
        self.conectar_banco = conexao_banco.conexao_banco()


    def criar_tabelas(self):
        cursor = self.conectar_banco.cursor()

        cursor.execute( """
            
        
        CREATE TABLE IF NOT EXISTS estoque  (
        id INT AUTO_INCREMENT, 
        nome_do_material VARCHAR (200),
        tipo_de_material VARCHAR(200),
        quantidade_do_material INT CHEK (quantidade_do_material -> 0),
        dataderegistro DATETIME,
        responsavel_pelo_registro VARCHAR (300) NOT NULL,
        PRIMARY KEY(id));

        
        """
                       
        )
        

        self.conectar_banco.commit()
        cursor.close()

        