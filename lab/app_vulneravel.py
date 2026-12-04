"""Exemplo intencionalmente vulnerável para estudo de AppSec em laboratório.

NÃO use este padrão em projetos reais: a consulta SQL abaixo concatena
diretamente os dados digitados pelo usuário, abrindo brecha para SQL Injection.
"""

import sqlite3


def criar_banco(caminho=":memory:"):
    conn = sqlite3.connect(caminho)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT OR IGNORE INTO usuarios (username, password) VALUES ('admin', 'SenhaForteLab#2026')"
    )
    conn.commit()
    return conn


def login(conn, username, password):
    cursor = conn.cursor()
    # Vulnerabilidade: concatenação direta da entrada do usuário na query SQL.
    query = (
        f"SELECT id, username FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = criar_banco()
    print("=== Login de laboratório (versão vulnerável) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")
    resultado = login(conexao, user, pwd)
    if resultado:
        print(f"Acesso liberado para: {resultado[1]}")
    else:
        print("Usuário ou senha inválidos.")
    conexao.close()
