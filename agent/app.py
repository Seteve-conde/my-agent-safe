import hashlib
import hmac
import os
import sqlite3

CAMPO_BANCO = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
TAMANHO_SAL = 16
SENHA_MINIMA = 8


def _novo_hash(senha):
    sal = os.urandom(TAMANHO_SAL)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_PBKDF2
    )
    return f"pbkdf2_sha256${ITERACOES_PBKDF2}${sal.hex()}${digest.hex()}"


def _senha_confere(senha, hash_armazenado):
    try:
        algoritmo, iteracoes, sal_hex, digest_hex = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        iteracoes = int(iteracoes)
        if iteracoes < 100_000 or iteracoes > 2_000_000:
            return False
        digest = hashlib.pbkdf2_hmac(
            "sha256", senha.encode("utf-8"), bytes.fromhex(sal_hex), iteracoes
        )
        return hmac.compare_digest(digest.hex(), digest_hex)
    except (AttributeError, ValueError):
        return False


def _parece_hash(valor):
    return isinstance(valor, str) and valor.startswith("pbkdf2_sha256$")


def _conectar():
    return sqlite3.connect(CAMPO_BANCO)


def _migrar_senhas(conexao):
    cursor = conexao.cursor()
    cursor.execute("PRAGMA table_info(usuarios)")
    colunas = {linha[1] for linha in cursor.fetchall()}

    if "senha_hash" in colunas:
        return
    if "password" not in colunas:
        return

    cursor.execute("ALTER TABLE usuarios RENAME COLUMN password TO senha_hash")
    cursor.execute("SELECT id, senha_hash FROM usuarios")
    for id_usuario, valor in cursor.fetchall():
        if not _parece_hash(valor):
            cursor.execute(
                "UPDATE usuarios SET senha_hash = ? WHERE id = ?",
                (_novo_hash(valor), id_usuario),
            )
    conexao.commit()


def inicializar_banco():
    conexao = _conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS usuarios ("
            "id INTEGER PRIMARY KEY, "
            "username TEXT UNIQUE NOT NULL COLLATE NOCASE, "
            "senha_hash TEXT NOT NULL)"
        )
        _migrar_senhas(conexao)
        conexao.commit()
    finally:
        conexao.close()


def cadastrar_usuario(usuario, senha):
    usuario = (usuario or "").strip()

    if not usuario or not senha:
        return "Usuário e senha são obrigatórios."
    if len(usuario) > 64:
        return "Usuário muito longo."
    if len(senha) < SENHA_MINIMA:
        return f"A senha deve ter pelo menos {SENHA_MINIMA} caracteres."

    conexao = _conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO usuarios (username, senha_hash) VALUES (?, ?)",
            (usuario, _novo_hash(senha)),
        )
        conexao.commit()
        return "Usuário cadastrado."
    except sqlite3.IntegrityError:
        return "Usuário já existe."
    except sqlite3.Error:
        return "Não foi possível cadastrar."
    finally:
        conexao.close()


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = _conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT senha_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    except sqlite3.Error:
        return "Acesso Negado."
    finally:
        conexao.close()

    if linha is None:
        return "Acesso Negado."

    if _senha_confere(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."