"""Testes unitários locais, sem conexão de rede nem alvos externos."""
import sqlite3
import unittest
from app import login_vulneravel
from app_corrigido import login_corrigido


class TesteSQLInjection(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
        self.conn.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", ("aluna", "senha-de-lab"))

    def tearDown(self):
        self.conn.close()

    def test_login_normal(self):
        self.assertTrue(login_vulneravel(self.conn, "aluna", "senha-de-lab"))
        self.assertTrue(login_corrigido(self.conn, "aluna", "senha-de-lab"))

    def test_entrada_especial_nao_altera_consulta_corrigida(self):
        entrada = "' OR 1=1 -- "
        self.assertFalse(login_corrigido(self.conn, entrada, "qualquer"))

    def test_demonstracao_falha_no_codigo_vulneravel(self):
        # Entrada didática usada exclusivamente em banco SQLite em memória.
        entrada = "' OR 1=1 -- "
        self.assertTrue(login_vulneravel(self.conn, entrada, "qualquer"))


if __name__ == "__main__":
    unittest.main()
