import mysql.connector 

def conectar():
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="senai",
        database="saep_estoque",
    ) 
    return conexao

def cadastrar_produto(nome, categoria, quantidade, preco):
    conexao = conectar()
    cursor = conexao.cursor() 

    sql = """
    INSERT INTO produtos (nome, categoria, quantidade, preco)
    VALUES (%s, %s, %s, %s);
    """

    valores = (nome, categoria, quantidade, preco)

    cursor.execute(sql, valores)
    conexao.commit()

    cursor.close()
    conexao.close()

def listar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, nome, categoria, quantidade, preco FROM produtos")
    produtos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return produtos

def excluir_produto(id_produto):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM produtos WHERE id = %s", (id_produto,))
    conexao.commit()
    cursor.close()
    conexao.close()

def atualizar_produto(id_produto, nome, categoria, quantidade, preco):
    conexao = conectar()
    cursor = conexao.cursor()
    

    sql = """
    UPDATE produtos
    SET nome = %s, categoria = %s, quantidade = %s, preco = %s
    WHERE id = %s;
    """

    valores = (nome, categoria, quantidade, preco, id_produto)

    cursor.execute(sql, valores)
    conexao.commit()
    
    cursor.close()
    conexao.close()