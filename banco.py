import sqlite3


def conectar():
    return sqlite3.connect("database.db")


#--------- (TABELAS)

def criar_tabelas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alunos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        nome TEXT NOT NULL,

        idade INTEGER,

        email TEXT
    )
    """)

#--------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS disciplinas(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        nome_disciplina TEXT NOT NULL,

        carga_horaria INTEGER
    )
    """)

#--------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notas(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        id_aluno INTEGER,

        id_disciplina INTEGER,

        nota REAL,

        FOREIGN KEY(id_aluno)
        REFERENCES alunos(id),

        FOREIGN KEY(id_disciplina)
        REFERENCES disciplinas(id)
    )
    """)


#------------------------------- Alunos 

def cadastrar_aluno(nome, idade, email):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    INSERT INTO alunos(nome, idade, email)
    VALUES (?, ?, ?)
    """, (nome, idade, email))

    conexao.commit()
    conexao.close()


def listar_alunos():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT * FROM alunos
    """)

    alunos = cursor.fetchall()

    conexao.close()

    return alunos


def atualizar_aluno(id_aluno, nome, idade, email):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    UPDATE alunos
    SET nome = ?, idade = ?, email = ?
    WHERE id = ?
    """, (nome, idade, email, id_aluno))

    conexao.commit()
    conexao.close()


def excluir_aluno(id_aluno):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    DELETE FROM alunos
    WHERE id = ?
    """, (id_aluno,))
    conexao.commit()
    conexao.close()

#------------------------------- Disciplinas

def cadastrar_disciplina(nome_disciplina, carga_horaria):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    INSERT INTO disciplinas(nome_disciplina, carga_horaria)
    VALUES (?, ?)
    """, (nome_disciplina, carga_horaria))

    conexao.commit()
    conexao.close()


def listar_disciplinas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT * FROM disciplinas
    """)

    disciplinas = cursor.fetchall()

    conexao.close()

    return disciplinas


def atualizar_disciplina(id_disciplina, nome_disciplina, carga_horaria):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    UPDATE disciplinas
    SET nome_disciplina = ?, carga_horaria = ?
    WHERE id = ?
    """, (nome_disciplina, carga_horaria, id_disciplina))

    conexao.commit()
    conexao.close()


def excluir_disciplina(id_disciplina):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    DELETE FROM disciplinas
    WHERE id = ?
    """, (id_disciplina,))

    conexao.commit()
    conexao.close()

#------------------------------- Notas 

def cadastrar_nota(id_aluno, id_disciplina, nota):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    INSERT INTO notas(id_aluno, id_disciplina, nota)
    VALUES (?, ?, ?)
    """, (id_aluno, id_disciplina, nota))

    conexao.commit()
    conexao.close()


def listar_notas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT * FROM notas
    """)

    notas = cursor.fetchall()

    conexao.close()

    return notas


def atualizar_nota(id_nota, id_aluno, id_disciplina, nota):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    UPDATE notas
    SET id_aluno = ?, id_disciplina = ?, nota = ?
    WHERE id = ?
    """, (id_aluno, id_disciplina, nota, id_nota))

    conexao.commit()
    conexao.close()


def excluir_nota(id_nota):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    DELETE FROM notas
    WHERE id = ?
    """, (id_nota,))

#--------------------------

    conexao.commit()
    conexao.close()

def listar_relatorio_completo():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT

        alunos.id,
        alunos.nome,
        disciplinas.nome_disciplina,
        notas.nota

    FROM notas

    INNER JOIN alunos
        ON notas.id_aluno = alunos.id

    INNER JOIN disciplinas
        ON notas.id_disciplina = disciplinas.id
    """)

    dados = cursor.fetchall()

    conexao.close()

    return dados