"""Versão corrigida do login de laboratório usando consulta parametrizada e hash de senha."""

import hashlib
import hmac
import os
import sqlite3


def _gerar_hash(senha, salt=None):
    if salt is None:
        salt = os.urandom(16)
    derivada = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return salt.hex() + ":" + derivada.hex()


def _verificar_senha(senha, hash_salvo):
    salt_hex, esperada_hex = hash_salvo.split(":", 1)
    salt = bytes.fromhex(salt_hex)
    calculada = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return hmac.compare_digest(calculada.hex(), esperada_hex)


def criar_banco(caminho=":memory:"):
    conn = sqlite3.connect(caminho)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )
    cursor.execute("SELECT id FROM usuarios WHERE username = ?", ("admin",))
    if cursor.fetchone() is None:
        cursor.execute(
            "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
            ("admin", _gerar_hash("SenhaForteLab#2026")),
        )
    conn.commit()
    return conn


def login(conn, username, password):
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    if not username.strip() or not password:
        return None

    cursor = conn.cursor()
    # Consulta parametrizada separa instrução SQL dos dados informados pelo usuário.
    cursor.execute(
        "SELECT id, username, password_hash FROM usuarios WHERE username = ?",
        (username,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return None

    user_id, nome, password_hash = registro
    if not _verificar_senha(password, password_hash):
        return None

    return (user_id, nome)


if __name__ == "__main__":
    conexao = criar_banco()
    print("=== Login de laboratório (versão corrigida) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")
    resultado = login(conexao, user, pwd)
    if resultado:
        print(f"Acesso liberado para: {resultado[1]}")
    else:
        print("Usuário ou senha inválidos.")
    conexao.close()
