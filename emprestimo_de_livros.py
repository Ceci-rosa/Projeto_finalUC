import mysql.connector
import tkinter as tk
from tkinter import Toplevel, messagebox, Listbox
from datetime import datetime, timedelta

# Estilo visual simples (modo claro)
COR_FUNDO = "#f0f0f0"
COR_TEXTO = "#333333"
COR_BOTAO = "#4caf50"
COR_BOTAO_TEXTO = "#ffffff"
FONTE_TITULO = ("Cooper Black", 16, "bold")
FONTE_TEXTO = ("Cooper Black", 12)




bd = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = 'root',
    database = "Emprestimo_de_livros"
)

cursor = bd.cursor()
#funções

def aplicar_estilo(janela):
    janela.configure(bg=COR_FUNDO)


def cadastro_usuario(Nome,CPF,Tel, Data_nasc, janela):
    cursor.execute("INSERT INTO usuario (Nome, CPF, Tel, Data_nasc) values (%s,%s,%s,%s)", (Nome, CPF, Tel, Data_nasc ))
    bd.commit()
    messagebox.showinfo("Sucesso", "Usuário Cadastrado!", parent = janela)

def cadastrar_livro(Titulo, Autor):
    cursor.execute('INSERT INTO livros (Titulo, Autor) values (%s, %s)', (Titulo, Autor))
    bd.commit()
    messagebox.showinfo("Sucesso", "Livro Cadastrado", parent = janela)


def emprestimos(id_usuario, id_livro, janela):
    hoje = datetime.today().date()
    devolucao = hoje + timedelta(days = 7)
    cursor.execute("select disponivel from livros WHERE id_livro = %s", (id_livro,))
    resultado = cursor.fetchone()
    if resultado and resultado[0]:
        cursor.execute("INSERT INTO emprestimo (id_usuario, id_livro, data_empres, data_devo) values (%s,%s,%s,%s)",( id_usuario,id_livro,hoje,devolucao))
        cursor.execute("Update livros SET disponivel = FALSE where id_livro = %s", (id_livro,))
        bd.commit()
        messagebox.showinfo("Sucesso", "Livro emprestado", parent = janela)
    
    else:
        messagebox.showinfo("Erro", "Livro indisponivel", parent = janela)

def devolver(id_livro, janela):
    cursor.execute("UPDATE emprestimo SET devolvido = TRUE WHERE id_livro = %s AND devolvido = FALSE ", (id_livro,))
    cursor.execute("UPDATE livros set Disponivel = TRUE WHERE id_livro = %s", (id_livro,))
    bd.commit()
    messagebox.showinfo("Sucesso", "Livro Devolvido", parent=janela)
   

#telas
def  tela_cadastro():

    janela = Toplevel()
    janela.title("Cadastro de Usuário")
    janela.geometry("800x600")
    aplicar_estilo(janela)

    tk.Label(janela, text="Cadastrar Usuário" , font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack(pady=20)
    
    tk.Label(janela, text= "Nome", font=FONTE_TEXTO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_nome = tk.Entry(janela, font=FONTE_TEXTO)
    entrada_nome.pack()
    
    tk.Label(janela, text="CPF",  font=FONTE_TEXTO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_cpf = tk.Entry(janela, font=FONTE_TEXTO)
    entrada_cpf.pack()
    
    tk.Label(janela, text="Telefone", font=FONTE_TEXTO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_tel = tk.Entry(janela, font=FONTE_TEXTO)
    entrada_tel.pack()
    
    tk.Label(janela, text="Data de Nascimento",  font=FONTE_TEXTO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_nasc = tk.Entry(janela, font=FONTE_TEXTO)
    entrada_nasc.pack()
    
    tk.Button(janela, text = "Cadastrar Usuário",font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = lambda: cadastro_usuario(entrada_nome.get(), entrada_cpf.get(), entrada_tel.get(), entrada_nasc.get(), janela)).pack(pady=20)

    



#tela livro
def tela_livro():
    janela = Toplevel()
    janela.title("Cadastro de Livro")
    janela.geometry("800x600")
    aplicar_estilo(janela)

    tk.Label(janela, text = "Cadastrar Livro", font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack(pady = 20 )
    
    tk.Label(janela, text = "Titulo", font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_titulo = tk.Entry(janela,  font=FONTE_TEXTO)
    entrada_titulo.pack()
    
    tk.Label(janela, text = "Autor", font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_autor = tk.Entry(janela,  font=FONTE_TEXTO)
    entrada_autor.pack()

    tk.Button(janela, text = "Cadastrar Livro", font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = lambda: cadastrar_livro(entrada_titulo.get(), entrada_autor.get(), janela) ).pack(pady=20)

def tela_disponiveis():
    janela = Toplevel()
    janela.title("Livros Disponíveis")
    janela.geometry("400x300")
    aplicar_estilo(janela)

    lista = Listbox(janela, width = 50,  font=FONTE_TEXTO)
    lista.pack(pady=10)

    cursor.execute("SELECT id_livro, Titulo, Autor from livros where Disponivel = TRUE")
    for l in cursor.fetchall():
        lista.insert(tk.END, f"{l[0]} - {l[1]} ({l[2]})")


def tela_emprestimo():
    janela = Toplevel()
    janela.title("Emprestimo")
    janela.geometry("800x600")
    aplicar_estilo(janela)

    tk.Label(janela, text = "Emprestimo de Livro", font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack(pady = 20)

    tk.Label(janela, text = "Id Usuario",  font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_id_usuario = tk.Entry(janela,  font=FONTE_TEXTO)
    entrada_id_usuario.pack()

    tk.Label(janela, text = "Id Livro",  font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack()
    entrada_id_livro = tk.Entry(janela,  font=FONTE_TEXTO)
    entrada_id_livro.pack()

    tk.Button(janela, text = "Fazer Emprestimo", font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = lambda: emprestimos(entrada_id_usuario.get(), entrada_id_livro.get(), janela)).pack(pady= 20)


def tela_devolver():
    janela = Toplevel()
    janela.title("Devolver Livro")
    janela.geometry("800x600")
    aplicar_estilo(janela)
    
    tk.Label(janela, text="Digite o ID do Livro a devolver",font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack(pady=20)

    entrada_id_livro = tk.Entry(janela,  font=FONTE_TEXTO)
    entrada_id_livro.pack()

    tk.Button(janela, text = "Devolver Livro", font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = lambda: devolver(entrada_id_livro.get(), janela)).pack(pady=20)


#tela inicial
janela = tk.Tk()
janela.title("Gerenciamento de Emprestimos")
janela.geometry("800x600")
aplicar_estilo(janela)
tk.Label(janela, text= "Bem Vindo à Biblioteca",font=FONTE_TITULO, fg=COR_TEXTO, bg=COR_FUNDO).pack(pady=20)
tk.Button(janela,text="Cadastrar usuario",width= 25, font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command= tela_cadastro).pack(pady=15)
tk.Button(janela, text ="Cadastrar Livro", width= 25, font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = tela_livro).pack(pady=15)
tk.Button(janela, text="Ver Disponiveis",width= 25, font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command= tela_disponiveis).pack(pady=15)
tk.Button(janela, text="Fazer Emprestimos", width= 25, font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = tela_emprestimo).pack(pady=15)
tk.Button(janela, text="Devolver",width=25, font=FONTE_TEXTO, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command = tela_devolver).pack(pady = 15)

janela.mainloop()

