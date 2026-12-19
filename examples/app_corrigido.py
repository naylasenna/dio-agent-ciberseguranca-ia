"""Demonstração didática local de SQL parametrizado; sem autenticação de produção."""
import sqlite3


def login_corrigido(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # Os parâmetros são tratados como dados, sem concatenar entrada no SQL.
    sql = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(sql, (usuario, senha)).fetchone() is not None

# Em um sistema real, NUNCA armazene nem compare senhas em texto puro:
# use hash de senha com algoritmo próprio para senhas e verificação segura.
