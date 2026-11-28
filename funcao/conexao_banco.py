import mysql.connector

def conexao_banco():

    conexao = mysql.connector.connect(


        host = "127.0.0.1",

        user = "root",

        password = "douglas@@123",

        port = 3306,
        
        database = "estoqueCON"


    )

    return conexao