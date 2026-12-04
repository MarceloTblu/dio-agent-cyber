"""Testes locais em banco em memória comparando o login vulnerável e o corrigido."""

import unittest

from lab import app, app_vulneravel


class TestLoginSqlInjection(unittest.TestCase):
    def test_versao_vulneravel_permite_bypass_por_sqli(self):
        conn = app_vulneravel.criar_banco()
        try:
            # Payload clássico altera a lógica da cláusula WHERE na query concatenada.
            resultado = app_vulneravel.login(conn, "admin' --", "qualquer_coisa")
            self.assertIsNotNone(resultado)
            self.assertEqual(resultado[1], "admin")
        finally:
            conn.close()

    def test_versao_corrigida_autentica_usuario_valido(self):
        conn = app.criar_banco()
        try:
            resultado = app.login(conn, "admin", "SenhaForteLab#2026")
            self.assertIsNotNone(resultado)
            self.assertEqual(resultado[1], "admin")
        finally:
            conn.close()

    def test_versao_corrigida_bloqueia_sqli_e_senha_errada(self):
        conn = app.criar_banco()
        try:
            self.assertIsNone(app.login(conn, "admin' --", "qualquer_coisa"))
            self.assertIsNone(app.login(conn, "' OR '1'='1", "' OR '1'='1"))
            self.assertIsNone(app.login(conn, "admin", "senha_errada"))
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
