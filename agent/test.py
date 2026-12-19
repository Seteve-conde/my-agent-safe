import os
import sqlite3
import tempfile
import unittest

import app


class TestSegurancaLogin(unittest.TestCase):
    def setUp(self):
        self.diretorio_temporario = tempfile.TemporaryDirectory()
        banco_original = app.CAMPO_BANCO
        app.CAMPO_BANCO = os.path.join(
            self.diretorio_temporario.name, "teste.db"
        )
        self.addCleanup(self.diretorio_temporario.cleanup)
        self.addCleanup(setattr, app, "CAMPO_BANCO", banco_original)

        app.inicializar_banco()
        self.assertEqual(
            app.cadastrar_usuario("aluna", "senha-segura-123"),
            "Usuário cadastrado.",
        )

    def test_login_com_credenciais_validas(self):
        resultado = app.fazer_login("aluna", "senha-segura-123")
        self.assertEqual(resultado, "Acesso Permitido!")

    def test_senha_incorreta_e_usuario_inexistente_sao_negados(self):
        senha_incorreta = app.fazer_login("aluna", "senha-errada")
        usuario_inexistente = app.fazer_login("nao-existe", "senha-errada")

        self.assertEqual(senha_incorreta, "Acesso Negado.")
        self.assertEqual(usuario_inexistente, senha_incorreta)

    def test_entrada_sql_nao_autentica_usuario(self):
        entrada = "' OR '1'='1"
        resultado = app.fazer_login(entrada, "qualquer-senha")
        self.assertEqual(resultado, "Acesso Negado.")

    def test_senha_nao_e_armazenada_em_texto_plano(self):
        conexao = sqlite3.connect(app.CAMPO_BANCO)
        try:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT senha_hash FROM usuarios WHERE username = ?",
                ("aluna",),
            )
            senha_armazenada = cursor.fetchone()[0]
        finally:
            conexao.close()

        self.assertNotEqual(senha_armazenada, "senha-segura-123")
        self.assertTrue(senha_armazenada.startswith("pbkdf2_sha256$"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
