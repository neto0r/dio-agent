import hashlib
import hmac
import secrets
import sqlite3

DB_PATH = "banco_de_dados.db"

# Parâmetros do scrypt (função de derivação de chave lenta, feita para senhas)
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
SALT_BYTES = 16


def gerar_hash_senha(senha: str) -> str:
    """Gera um hash seguro da senha no formato 'scrypt$<salt_hex>$<hash_hex>'."""
    salt = secrets.token_bytes(SALT_BYTES)
    derivada = hashlib.scrypt(
        senha.encode("utf-8"), salt=salt, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P
    )
    return f"scrypt${salt.hex()}${derivada.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Compara a senha com o hash armazenado em tempo constante."""
    try:
        algoritmo, salt_hex, hash_hex = hash_armazenado.split("$")
    except ValueError:
        return False
    if algoritmo != "scrypt":
        return False
    derivada = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=bytes.fromhex(salt_hex),
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
    )
    return hmac.compare_digest(derivada.hex(), hash_hex)


# Hash "isca" usado quando o usuário não existe, para que a resposta demore
# o mesmo tempo e não revele quais usuários estão cadastrados.
_HASH_FALSO = gerar_hash_senha(secrets.token_hex(16))


def criar_usuario(usuario: str, senha: str) -> None:
    """Cadastra um usuário guardando apenas o hash da senha."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO usuarios (usuario, password) VALUES (?, ?)",
            (usuario, gerar_hash_senha(senha)),
        )


def fazer_login(usuario: str, senha: str) -> str:
    # Consulta parametrizada: o driver envia 'usuario' como DADO, nunca como SQL.
    # A senha não entra na query; ela é verificada em Python contra o hash.
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.execute(
            "SELECT password FROM usuarios WHERE usuario = ?", (usuario,)
        )
        resultado = cursor.fetchone()
    finally:
        conn.close()

    hash_armazenado = resultado[0] if resultado else _HASH_FALSO
    senha_ok = verificar_senha(senha, hash_armazenado)

    if resultado and senha_ok:
        return "Acesso permitido"
    return "Acesso negado"
