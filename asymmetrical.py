"""Генерация ключей RSA и шифрование симметричного ключа."""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def generate_rsa_keys() -> tuple[rsa.RSAPrivateKey, rsa.RSAPublicKey]:
    """Генерирует пару RSA-ключей размером 2048 бит."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    print("Приватный и публичный ключи сгенерированы")
    return private_key, public_key


def encrypt_sym_key(sym_key: bytes, public_key: rsa.RSAPublicKey) -> bytes:
    """Шифрует симметричный ключ с использованием RSA-OAEP и SHA256."""
    encrypted_key = public_key.encrypt(
        sym_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    print("Симметричный ключ успешно зашифрован при помощи публичного ключа")
    return encrypted_key


def decrypt_sym_key(encrypted_sym_key: bytes, private_key: rsa.RSAPrivateKey) -> bytes:
    """Расшифровывает симметричный ключ приватным RSA-ключом."""
    sym_key = private_key.decrypt(
        encrypted_sym_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
    print("Симметричный ключ успешно дешифрован при помощи приватного ключа")
    return sym_key
