"""
database/connection.py
Gerencia a conexão com o banco de dados SQLite.
"""

import sqlite3
from pathlib import Path

# Caminho do banco de dados na raiz do projeto
DB_PATH = Path(__file__).resolve().parent.parent / "app.db"


def get_connection() -> sqlite3.Connection:
    """
    Retorna uma conexão com o banco de dados SQLite.
    Ativa foreign keys e configura o row_factory para
    que as linhas sejam acessíveis como dicionários.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row          # acesso por nome de coluna
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """
    Cria as tabelas necessárias caso ainda não existam.
    Deve ser chamada uma vez na inicialização da aplicação.
    """
    create_users_table = """
    CREATE TABLE IF NOT EXISTS users (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        name       TEXT    NOT NULL,
        email      TEXT    NOT NULL UNIQUE,
        created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
        updated_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    );
    """
    with get_connection() as conn:
        conn.execute(create_users_table)
        conn.commit()
