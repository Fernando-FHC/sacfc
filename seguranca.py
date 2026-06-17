import hashlib
import random
import string
def gerar_salt(tamanho=8):
    caracteres = string.ascii_letters + string.digits
    return "".join(random.choice(caracteres) for _ in range(tamanho))
def gerar_hash_senha(senha: str):
    salt = gerar_salt()
    texto = senha + salt
    hash_senha = hashlib.sha256(texto.encode("utf-8")).hexdigest()
    return hash_senha, salt
def verificar_senha(senha: str, hash_armazenado: str, salt_armazenado: str) -> bool:
    texto = senha + salt_armazenado
    hash_calculado = hashlib.sha256(texto.encode("utf-8")).hexdigest()
    return hash_calculado == hash_armazenado