import tkinter as tk
from tkinter import messagebox 
from tkinter import ttk
from banco import atualizar_produto, cadastrar_produto, listar_produtos, excluir_produto


janela = tk.Tk()
janela.title("Sistema de Estoque")
janela.geometry("900x650")



#Tabela de produtos
titulo = tk.Label(
    janela, 
    text = " Sistema de Controle de Estoque ", 
    font=("Arial", 18, "bold"),
    borderwidth=2,
    relief="solid",
    background="#f4f7fb",
)
titulo.pack(pady = 10,)

frame_nome = tk.Frame(janela,)
frame_nome.pack(pady=5)

#Campos (NOME)
tk.Label(frame_nome, text="Nome do produto: ").pack()
entrada_nome = tk.Entry(frame_nome, width=40)
entrada_nome.pack()

#Campos (CATEGORIA)
tk.Label(janela, text="Categoria: ").pack()
entrada_categoria = tk.Entry(janela, width=40)
entrada_categoria.pack()

#Campos (QUANTIDADE)
tk.Label(janela, text="Quantidade: ").pack()
entrada_quantidade = tk.Entry(janela, width=40)
entrada_quantidade.pack()

#Campos (PREÇO)
tk.Label(janela, text="Preço: ").pack()
entrada_preco = tk.Entry(janela, width=40)
entrada_preco.pack()

def limpar_campos():
    entrada_nome.delete(0, tk.END)
    entrada_categoria.delete(0, tk.END)
    entrada_quantidade.delete(0, tk.END)
    entrada_preco.delete(0, tk.END)


botao_limpar = tk.Button(
    janela,
    text="Limpar Campos",
    command=limpar_campos,
    width=20   ,
    background="#f4f7fb",
    fg="black",
    font=("Arial", 10, "bold")
)

botao_limpar.pack(pady=10, )


def salvar():
    nome = entrada_nome.get()
    categoria = entrada_categoria.get()
    quantidade = entrada_quantidade.get()
    preco = entrada_preco.get()


    if nome == "" or categoria == "" or quantidade == "" or preco == "":
        messagebox.showwarning("Atenção", "Todos os campos devem ser preenchidos")
        return 
    
    try:
        quantidade = int(quantidade)
        preco = float(preco)
    except ValueError:
        messagebox.showwarning(
            "Atençao", "Quantidade deve ser número inteiro e o preço deve usar ponto. Exemplo 2.50"
        )
        return
    
    if quantidade < 0:
        messagebox.showwarning("Atenção", "A quantidade não pode ser negativa.")
        return
    
    if preco <= 0:
        messagebox.showwarning("Atenção", "O preco deve ser maior que zero.")
        return
    
    cadastrar_produto(nome, categoria, int(quantidade), float(preco))

    
    
    entrada_nome.delete(0, tk.END)
    entrada_categoria.delete(0, tk.END)
    entrada_quantidade.delete(0, tk.END)
    entrada_preco.delete(0, tk.END)

    messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")
    limpar_campos()
    atualizar_tabela()


botao_salvar = tk.Button(janela, text="Cadastrar Produto", command=salvar, width    = 25, background="green", fg="white", font=("Arial", 10, "bold"))
botao_salvar.pack(pady=10)

style = ttk.Style()
style.theme_use("default")
style.configure("Custom.Treeview", 
    background="white", 
    foreground="black", 
    fieldbackground="white"
)

tabela = ttk.Treeview(
    janela,
    columns=("id", "nome", "categoria", "quantidade", "preco"),
    show="headings",
    style="Custom.Treeview"
)


tabela.heading("id", text="ID")
tabela.heading("nome", text="nome")
tabela.heading("categoria", text="categoria")
tabela.heading("quantidade", text="Qtd")
tabela.heading("preco", text="preco")

tabela.column("id", width=50)
tabela.column("nome", width=160)
tabela.column("categoria", width=140)
tabela.column("quantidade", width=80)
tabela.column("preco", width=80)

tabela.pack(pady=10)



def atualizar_tabela():
    for item in tabela.get_children():
        tabela.delete(item)
    
    produtos = listar_produtos()

    for produto in produtos:
        tabela.insert("", tk.END, values=produto)

atualizar_tabela()

def excluir():
    item_selecionado = tabela.selection()

    if not item_selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto para excluir.")
        return
    
    item = tabela.item(item_selecionado)
    id_produto = item["values"][0]

    excluir_produto(id_produto)
    atualizar_tabela()

    messagebox.showinfo("Sucesso", "Produto excluido com sucesso!")

frame_botoes_acoes = tk.Frame(janela, bg="#f4f7fb")
frame_botoes_acoes.pack(pady=10)

botao_excluir = tk.Button (
    frame_botoes_acoes,
    text="Excluir Produto", 
    command=excluir,
    width=20,
    bg="#e74c3c",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="raised",
    bd=2,
    activebackground="#c0392b",
    activeforeground="white"
)
botao_excluir.pack(side=tk.LEFT, padx=6)


def verificar_estoque_baixo(): 
    produtos = listar_produtos() 
    alerta = [] 
 
    for produto in produtos: 
        nome = produto[1] 
        quantidade = produto[3] 
 
        if quantidade < 5: 
            alerta.append(nome) 
 
    if alerta: 
        mensagem = "Produtos com estoque baixo:\n" + "\n".join(alerta) 
        messagebox.showwarning("Estoque baixo", mensagem) 
    else: 
        messagebox.showinfo("Estoque", "Nenhum produto com estoque baixo.") 

botao_estoque = tk.Button( 
    frame_botoes_acoes, 
    text="Verificar Estoque Baixo", 
    command=verificar_estoque_baixo, 
    width=24,
    bg="#f39c12",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="raised",
    bd=2,
    activebackground="#d68910",
    activeforeground="white"
) 
botao_estoque.pack(side=tk.LEFT, padx=6)


def atualizar():
    item_selecionado = tabela.selection()

    if not item_selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto para atualizar.")
        return
    
    item = tabela.item(item_selecionado)
    id_produto = item["values"][0]

    nome = entrada_nome.get()
    categoria = entrada_categoria.get()
    quantidade = entrada_quantidade.get()
    preco = entrada_preco.get()

    if nome == "" or categoria == "" or quantidade == "" or preco == "":
        messagebox.showwarning("Atenção", "Todos os campos devem ser preenchidos")
        return 
    
    try:
        quantidade = int(quantidade)
        preco = float(preco)
    except ValueError:
        messagebox.showwarning(
            "Atençao", "Quantidade deve ser número inteiro e o preço deve usar ponto. Exemplo 2.50"
        )
        return
    
    if quantidade < 0:
        messagebox.showwarning("Atenção", "A quantidade não pode ser negativa.")
        return
    
    if preco <= 0:
        messagebox.showwarning("Atenção", "O preco deve ser maior que zero.")
        return

    
    atualizar_produto(id_produto, nome, categoria, quantidade, preco)
    atualizar_tabela()
    limpar_campos()
    messagebox.showinfo("Sucesso", "Produto atualizado com sucesso!")

botao_atualizar = tk.Button(
    frame_botoes_acoes,
    text="Atualizar Produto",
    command=atualizar,
    width=20,
    bg="#3498db",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="raised",
    bd=2,
    activebackground="#2980b9",
    activeforeground="white"
)
botao_atualizar.pack(side=tk.LEFT, padx=6)

janela.mainloop()

