"""Exemplo INTENCIONALMENTE vulnerável: somente leitura e revisão local."""
import sqlite3


def login_vulneravel(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # NÃO FAÇA ISSO EM PRODUÇÃO: concatenação permite alterar a consulta SQL.
    sql = "SELECT id FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    return conn.execute(sql).fetchone() is not None
