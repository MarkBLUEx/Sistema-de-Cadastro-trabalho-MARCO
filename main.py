import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import json
from banco import *
import os

criar_tabelas()

#---------------

janela = tk.Tk()
janela.title("Sistema de Cadastro de Alunos")
janela.geometry("1100x700")
janela.resizable(False, False)

LARGURA_CAMPOS = 35

#--------------- (ABAS)

notebook = ttk.Notebook(janela)

notebook.pack(
    fill="both",
    expand=True
)

aba_alunos = tk.Frame(notebook)
aba_disciplinas = tk.Frame(notebook)
aba_notas = tk.Frame(notebook)
aba_relatorio = tk.Frame(notebook)

notebook.add(
    aba_alunos,
    text="Alunos"
)

notebook.add(
    aba_disciplinas,
    text="Disciplinas"
)

notebook.add(
    aba_notas,
    text="Notas"
)

notebook.add(
    aba_relatorio,
    text="Relatório Geral"
)

#--------------- (FUNÇÕES)

def limpar_campos():
    campo_id.config(state="normal")
    campo_id.delete(0, tk.END)
    campo_nome.delete(0, tk.END)
    campo_idade.delete(0, tk.END)
    campo_email.delete(0, tk.END)
    campo_id.config(state="readonly")


def atualizar_lista():

    for item in tabela.get_children():
        tabela.delete(item)

    alunos = listar_alunos()

    for aluno in alunos:

        tabela.insert(
            "",
            tk.END,
            values=(
                aluno[0],
                aluno[1],
                aluno[2],
                aluno[3]
            )
        )


def cadastrar():

    nome = campo_nome.get()
    idade = campo_idade.get()
    email = campo_email.get()

    if nome == "" or idade == "" or email == "":

        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )

        return

    cadastrar_aluno(
        nome,
        idade,
        email
    )

    exportar_dados_json(False)
    atualizar_lista()
    limpar_campos()


def selecionar_aluno(event):

    item = tabela.selection()

    if item:
        valores = tabela.item(
            item,
            "values"
        )

        campo_id.config(
            state="normal"
        )

        campo_id.delete(0, tk.END)
        campo_nome.delete(0, tk.END)
        campo_idade.delete(0, tk.END)
        campo_email.delete(0, tk.END)

        campo_id.insert(0, valores[0])
        campo_nome.insert(0, valores[1])
        campo_idade.insert(0, valores[2])
        campo_email.insert(0, valores[3])

        campo_id.config(
            state="readonly"
        )


def editar():

    id_aluno = campo_id.get()

    if id_aluno == "":
        return

    atualizar_aluno(
        id_aluno,
        campo_nome.get(),
        campo_idade.get(),
        campo_email.get()
    )

    exportar_dados_json(False)
    atualizar_lista()
    limpar_campos()


def excluir():

    id_aluno = campo_id.get()

    if id_aluno == "":
        return
    
    confirmar = messagebox.askyesno(
        "Confirmação",
        "Deseja realmente excluir este aluno?"
    )

    if not confirmar:
        return

    excluir_aluno(
        id_aluno
    )

    exportar_dados_json(False)
    atualizar_lista()
    limpar_campos()


#------------------

def atualizar_lista_disciplinas():

    for item in tabela_disciplinas.get_children():
        tabela_disciplinas.delete(item)

    disciplinas = listar_disciplinas()

    for disciplina in disciplinas:

        tabela_disciplinas.insert(
            "",
            tk.END,
            values=(
                disciplina[0],
                disciplina[1],
                disciplina[2]
            )
        )

def cadastrar_disciplina_interface():

    if (
        campo_disciplina.get() == ""
        or
        campo_carga_horaria.get() == ""
    ):

        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )

        return

    cadastrar_disciplina(
        campo_disciplina.get(),
        campo_carga_horaria.get()
    )

    exportar_dados_json(False)
    atualizar_lista_disciplinas()
    limpar_campos_disciplina()

def selecionar_disciplina(event):

    item = tabela_disciplinas.selection()

    if item:
        valores = tabela_disciplinas.item(
            item,
            "values"
        )

        campo_id_disciplina.config(
            state="normal"
        )

        campo_id_disciplina.delete(0, tk.END)
        campo_disciplina.delete(0, tk.END)
        campo_carga_horaria.delete(0, tk.END)

        campo_id_disciplina.insert(0, valores[0])
        campo_disciplina.insert(0, valores[1])
        campo_carga_horaria.insert(0, valores[2])

        campo_id_disciplina.config(
            state="readonly"
        )

def editar_disciplina():

    id_disciplina = campo_id_disciplina.get()

    if id_disciplina == "":
        return

    atualizar_disciplina(
        id_disciplina,
        campo_disciplina.get(),
        campo_carga_horaria.get()
    )

    exportar_dados_json(False)
    atualizar_lista_disciplinas()
    limpar_campos_disciplina()

def excluir_disciplina_interface():

    id_disciplina = campo_id_disciplina.get()

    if id_disciplina == "":
        return
    
    confirmar = messagebox.askyesno(
        "Confirmação",
        "Deseja realmente excluir esta disciplina?"
    )

    if not confirmar:
        return

    excluir_disciplina(
        id_disciplina
    )

    exportar_dados_json(False)
    atualizar_lista_disciplinas()
    limpar_campos_disciplina()

def limpar_campos_disciplina():

    campo_id_disciplina.config(
        state="normal"
    )

    campo_id_disciplina.delete(0, tk.END)
    campo_disciplina.delete(0, tk.END)
    campo_carga_horaria.delete(0, tk.END)

    campo_id_disciplina.config(
        state="readonly"
    )

#-------------

def atualizar_lista_notas():

    for item in tabela_notas.get_children():
        tabela_notas.delete(item)

    notas = listar_notas()

    for nota in notas:

        tabela_notas.insert(
            "",
            tk.END,
            values=(
                nota[0],
                nota[1],
                nota[2],
                nota[3]
            )
        )

def cadastrar_nota_interface():


    if (
        campo_id_aluno_nota.get() == ""
        or
        campo_id_disciplina_nota.get() == ""
        or
        campo_nota.get() == ""
    ):

        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )

        return 

    cadastrar_nota(
        campo_id_aluno_nota.get(),
        campo_id_disciplina_nota.get(),
        campo_nota.get()
    )   

    exportar_dados_json(False)
    atualizar_lista_notas()
    limpar_campos_nota()
    atualizar_relatorio()

def selecionar_nota(event):

    item = tabela_notas.selection()

    if item:
        valores = tabela_notas.item(
            item,
            "values"
        )

        campo_id_nota.config(
            state="normal"
        )

        campo_id_nota.delete(0, tk.END)
        campo_id_aluno_nota.delete(0, tk.END)
        campo_id_disciplina_nota.delete(0, tk.END)
        campo_nota.delete(0, tk.END)

        campo_id_nota.insert(0, valores[0])
        campo_id_aluno_nota.insert(0, valores[1])
        campo_id_disciplina_nota.insert(0, valores[2])
        campo_nota.insert(0, valores[3])

        campo_id_nota.config(
            state="readonly"
        )

def editar_nota():

    id_nota = campo_id_nota.get()

    if id_nota == "":
        return

    atualizar_nota(
        id_nota,
        campo_id_aluno_nota.get(),
        campo_id_disciplina_nota.get(),
        campo_nota.get()
    )

    exportar_dados_json(False)
    atualizar_lista_notas()
    limpar_campos_nota()
    atualizar_relatorio()

def excluir_nota_interface():

    id_nota = campo_id_nota.get()

    if id_nota == "":
        return
    
    confirmar = messagebox.askyesno(
        "Confirmação",
        "Deseja realmente excluir esta nota?"
    )

    if not confirmar:
        return

    excluir_nota(
        id_nota
    )

    exportar_dados_json(False)
    atualizar_lista_notas()
    limpar_campos_nota()
    atualizar_relatorio()

def limpar_campos_nota():

    campo_id_nota.config(
        state="normal"
    )

    campo_id_nota.delete(0, tk.END)
    campo_id_aluno_nota.delete(0, tk.END)
    campo_id_disciplina_nota.delete(0, tk.END)
    campo_nota.delete(0, tk.END)

    campo_id_nota.config(
        state="readonly"
    )

#--------------- (JSON/EXPORTAÇÃO)

def exportar_dados_json(mostrar_mensagem=True):
    try:

        dados_sistema = {
            "alunos": [],
            "disciplinas": [],
            "notas": []
        }
        
        alunos = listar_alunos()
        for alu in alunos:
            dados_sistema["alunos"].append({
                "id": alu[0],
                "nome": alu[1],
                "idade": alu[2],
                "email": alu[3]
            })
            
        disciplinas = listar_disciplinas()
        for disc in disciplinas:
            dados_sistema["disciplinas"].append({
                "id": disc[0],
                "nome_disciplina": disc[1],
                "carga_horaria": disc[2]
            })
            
        notas = listar_notas()
        for nt in notas:
            dados_sistema["notas"].append({
                "id": nt[0],
                "id_aluno": nt[1],
                "id_disciplina": nt[2],
                "nota": nt[3]
            })
            
        with open("dados_sistema.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados_sistema, arquivo, ensure_ascii=False, indent=4)
            
        if mostrar_mensagem:

            messagebox.showinfo(
                "Sucesso",
                "Dados exportados com sucesso para 'dados_sistema.json'!"
            )
        
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro ao exportar os dados: {e}")

def importar_dados_json():

    if not os.path.exists("dados_sistema.json"):
        return
    
    with open("dados_sistema.json","r",encoding="utf-8") as arquivo:

        dados = json.load(arquivo)

    

    for aluno in dados.get("alunos", []):

        cadastrar_aluno(

            aluno["nome"],

            aluno["idade"],

            aluno["email"]

        )

    for disciplina in dados["disciplinas"]:

        cadastrar_disciplina(

            disciplina["nome_disciplina"],

            disciplina["carga_horaria"]

        )

    for nota in dados["notas"]:

        cadastrar_nota(

            nota["id_aluno"],

            nota["id_disciplina"],

            nota["nota"]

        )

criar_tabelas()

if (
    len(listar_alunos()) == 0
    and
    len(listar_disciplinas()) == 0
    and
    len(listar_notas()) == 0
):
    importar_dados_json()
    atualizar_lista()
    atualizar_lista_disciplinas()
    atualizar_lista_notas()

def atualizar_relatorio():

    for item in tabela_relatorio.get_children():
        tabela_relatorio.delete(item)

    dados = listar_relatorio_completo()

    for linha in dados:

        tabela_relatorio.insert(
            "",
            tk.END,
            values=linha
        )

#------------------------------- Aba Alunos 

aba_alunos.grid_columnconfigure(0, weight=1)

frame_inputs_alunos = tk.Frame(aba_alunos)
frame_inputs_alunos.grid(row=0, column=0, pady=10, sticky="n")

tk.Label(
    frame_inputs_alunos,
    text="ID:"
).grid(row=0, column=0, padx=10, pady=10, sticky="e")

campo_id = tk.Entry(
    frame_inputs_alunos,
    state="readonly",
    width=LARGURA_CAMPOS
)
campo_id.grid(row=0, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_alunos,
    text="Nome:"
).grid(row=1, column=0, padx=10, pady=10, sticky="e")

campo_nome = tk.Entry(
    frame_inputs_alunos,
    width=LARGURA_CAMPOS
)
campo_nome.grid(row=1, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_alunos,
    text="Idade:"
).grid(row=2, column=0, padx=10, pady=10, sticky="e")

campo_idade = tk.Entry(
    frame_inputs_alunos,
    width=LARGURA_CAMPOS
)
campo_idade.grid(row=2, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_alunos,
    text="Email:"
).grid(row=3, column=0, padx=10, pady=10, sticky="e")

campo_email = tk.Entry(
    frame_inputs_alunos,
    width=LARGURA_CAMPOS
)
campo_email.grid(row=3, column=1, columnspan=2, sticky="w", padx=10)

frame_botoes_alunos = tk.Frame(aba_alunos)
frame_botoes_alunos.grid(row=1, column=0, pady=10, sticky="n")

tk.Button(
    frame_botoes_alunos,
    text="Cadastrar",
    command=cadastrar,
    width=12
).grid(row=0, column=0, padx=10)

tk.Button(
    frame_botoes_alunos,
    text="Editar",
    command=editar,
    width=12
).grid(row=0, column=1, padx=10)

tk.Button(
    frame_botoes_alunos,
    text="Excluir",
    command=excluir,
    width=12
).grid(row=0, column=2, padx=10)

colunas = (
    "ID",
    "Nome",
    "Idade",
    "Email"
)

tabela = ttk.Treeview(
    aba_alunos,
    columns=colunas,
    show="headings",
    height=15
)

for coluna in colunas:
    tabela.heading(coluna, text=coluna)

tabela.grid(
    row=2,
    column=0,
    padx=20,
    pady=10,
    sticky="nsew"
)

tabela.bind(
    "<<TreeviewSelect>>",
    selecionar_aluno
)

#------------------------------- Aba Disciplinas

aba_disciplinas.grid_columnconfigure(0, weight=1)

frame_inputs_disciplinas = tk.Frame(aba_disciplinas)
frame_inputs_disciplinas.grid(row=0, column=0, pady=10, sticky="n")

tk.Label(
    frame_inputs_disciplinas,
    text="ID:"
).grid(row=0, column=0, padx=10, pady=10, sticky="e")

campo_id_disciplina = tk.Entry(
    frame_inputs_disciplinas,
    state="readonly",
    width=LARGURA_CAMPOS
)
campo_id_disciplina.grid(row=0, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_disciplinas,
    text="Disciplina:"
).grid(row=1, column=0, padx=10, pady=10, sticky="e")

campo_disciplina = tk.Entry(
    frame_inputs_disciplinas,
    width=LARGURA_CAMPOS
)
campo_disciplina.grid(row=1, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_disciplinas,
    text="Carga Horária:"
).grid(row=2, column=0, padx=10, pady=10, sticky="e")

campo_carga_horaria = tk.Entry(
    frame_inputs_disciplinas,
    width=LARGURA_CAMPOS
)
campo_carga_horaria.grid(row=2, column=1, columnspan=2, sticky="w", padx=10)

frame_botoes_disciplinas = tk.Frame(aba_disciplinas)
frame_botoes_disciplinas.grid(row=1, column=0, pady=10, sticky="n")

tk.Button(
    frame_botoes_disciplinas,
    text="Cadastrar",
    command=cadastrar_disciplina_interface,
    width=12
).grid(row=0, column=0, padx=10)

tk.Button(
    frame_botoes_disciplinas,
    text="Editar",
    command=editar_disciplina,
    width=12
).grid(row=0, column=1, padx=10)

tk.Button(
    frame_botoes_disciplinas,
    text="Excluir",
    command=excluir_disciplina_interface,
    width=12
).grid(row=0, column=2, padx=10)

colunas_disciplina = (
    "ID",
    "Disciplina",
    "Carga Horária"
)

tabela_disciplinas = ttk.Treeview(
    aba_disciplinas,
    columns=colunas_disciplina,
    show="headings",
    height=15
)

for coluna in colunas_disciplina:
    tabela_disciplinas.heading(coluna, text=coluna)

tabela_disciplinas.grid(
    row=2,
    column=0,
    padx=20,
    pady=10,
    sticky="nsew"
)

tabela_disciplinas.bind(
    "<<TreeviewSelect>>",
    selecionar_disciplina
)

#------------------------------- Aba Notas 

aba_notas.grid_columnconfigure(0, weight=1)

frame_inputs_notas = tk.Frame(aba_notas)
frame_inputs_notas.grid(row=0, column=0, pady=10, sticky="n")

tk.Label(
    frame_inputs_notas,
    text="ID Nota:"
).grid(row=0, column=0, padx=10, pady=10, sticky="e")

campo_id_nota = tk.Entry(
    frame_inputs_notas,
    state="readonly",
    width=LARGURA_CAMPOS
)
campo_id_nota.grid(row=0, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_notas,
    text="ID Aluno:"
).grid(row=1, column=0, padx=10, pady=10, sticky="e")

campo_id_aluno_nota = tk.Entry(
    frame_inputs_notas,
    width=LARGURA_CAMPOS
)
campo_id_aluno_nota.grid(row=1, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_notas,
    text="ID Disciplina:"
).grid(row=2, column=0, padx=10, pady=10, sticky="e")

campo_id_disciplina_nota = tk.Entry(
    frame_inputs_notas,
    width=LARGURA_CAMPOS
)
campo_id_disciplina_nota.grid(row=2, column=1, columnspan=2, sticky="w", padx=10)

tk.Label(
    frame_inputs_notas,
    text="Nota:"
).grid(row=3, column=0, padx=10, pady=10, sticky="e")

campo_nota = tk.Entry(
    frame_inputs_notas,
    width=LARGURA_CAMPOS
)
campo_nota.grid(row=3, column=1, columnspan=2, sticky="w", padx=10)

frame_botoes_notas = tk.Frame(aba_notas)
frame_botoes_notas.grid(row=1, column=0, pady=10, sticky="n")

tk.Button(
    frame_botoes_notas,
    text="Cadastrar",
    command=cadastrar_nota_interface,
    width=12
).grid(row=0, column=0, padx=10)

tk.Button(
    frame_botoes_notas,
    text="Editar",
    command=editar_nota,
    width=12
).grid(row=0, column=1, padx=10)

tk.Button(
    frame_botoes_notas,
    text="Excluir",
    command=excluir_nota_interface,
    width=12
).grid(row=0, column=2, padx=10)

colunas_notas = (
    "ID",
    "ID Aluno",
    "ID Disciplina",
    "Nota"
)

tabela_notas = ttk.Treeview(
    aba_notas,
    columns=colunas_notas,
    show="headings",
    height=15
)

for coluna in colunas_notas:
    tabela_notas.heading(coluna, text=coluna)

tabela_notas.grid(
    row=2,
    column=0,
    padx=20,
    pady=10,
    sticky="nsew"
)

tabela_notas.bind(
    "<<TreeviewSelect>>",
    selecionar_nota
)

#------------------------------- Aba Relatório

aba_relatorio.grid_columnconfigure(
    0,
    weight=1
)

colunas_relatorio = (
    "ID Aluno",
    "Aluno",
    "Disciplina",
    "Nota"
)

tabela_relatorio = ttk.Treeview(
    aba_relatorio,
    columns=colunas_relatorio,
    show="headings",
    height=20
)

for coluna in colunas_relatorio:

    tabela_relatorio.heading(
        coluna,
        text=coluna
    )

    tabela_relatorio.column(
        coluna,
        width=200,
        anchor="center"
    )

tabela_relatorio.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

#-------------------------------

frame_botoes_globais = tk.Frame(janela)
frame_botoes_globais.pack(pady=10, side="bottom")

btn_exportar = tk.Button(
    frame_botoes_globais,
    text="Exportar para JSON",
    command=exportar_dados_json,
    width=20,
    bg="#949494",      
    fg="white",
    font=("Arial", 10, "bold")
)
btn_exportar.pack()


atualizar_lista()
atualizar_lista_disciplinas()
atualizar_lista_notas()
atualizar_relatorio()

janela.mainloop()