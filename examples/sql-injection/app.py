"""Laboratorio didatico para demonstrar SQL Injection e mitigacao."""

import argparse
import sqlite3
import tempfile
from pathlib import Path


DEFAULT_DATABASE = Path(tempfile.gettempdir()) / "dio_security_agent_lab.sqlite"


def init_db(database_path=DEFAULT_DATABASE):
    database_path = Path(database_path)
    with sqlite3.connect(database_path) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users "
            "(id INTEGER PRIMARY KEY, username TEXT UNIQUE, role TEXT)"
        )
        connection.execute(
            "DELETE FROM users"
        )
        connection.executemany(
            "INSERT INTO users (username, role) VALUES (?, ?)",
            [
                ("alice", "analista"),
                ("bob", "auditor"),
                ("admin", "administrador"),
            ],
        )
    return str(database_path)


def vulnerable_login(username, database_path=DEFAULT_DATABASE):
    """Implementacao insegura usada apenas para aprendizado."""
    with sqlite3.connect(database_path) as connection:
        query = f"SELECT username, role FROM users WHERE username = '{username}'"
        try:
            return connection.execute(query).fetchall()
        except sqlite3.Error:
            return []


def secure_login(username, database_path=DEFAULT_DATABASE):
    """Implementacao segura usando consulta parametrizada."""
    with sqlite3.connect(database_path) as connection:
        query = "SELECT username, role FROM users WHERE username = ?"
        return connection.execute(query, (username,)).fetchall()


def main():
    parser = argparse.ArgumentParser(description="Laboratorio de SQL Injection")
    parser.add_argument("--mode", choices=("vulnerable", "secure"), default="vulnerable")
    parser.add_argument("--username", default="alice")
    parser.add_argument("--database", default=str(DEFAULT_DATABASE))
    args = parser.parse_args()

    init_db(args.database)
    if args.mode == "vulnerable":
        results = vulnerable_login(args.username, args.database)
    else:
        results = secure_login(args.username, args.database)

    print(f"Modo: {args.mode}")
    print(f"Usuario consultado: {args.username}")
    print(f"Resultado: {results}")


if __name__ == "__main__":
    main()
