pip install mysql-connector-python

ou

python -m pip install mysql-connector-python


#Banco de Dados

CREATE TABLE produtos (

id INT AUTO_INCREMENT PRIMARY KEY,

nome VARCHAR(100) NOT NULL,

categoria VARCHAR(100) NOT NULL,

quantidade INT NOT NULL,

preco DECIMAL(10, 2) NOT NULL

);

DESCRIBE produtos; #Descreve o banco!

#Update simples

UPDATE produtos SET nome = "Bolo de ", categoria = "Bolos", quantidade = "1", preco = "10"

WHERE id = 1;

SELECT * FROM produtos; #SELECT

TRUNCATE produtos; #Limpa apenas os dados

INSERT INTO produtos(nome, categoria, quantidade, preco)

VALUES ();


USE saep_estoque;