"""Симметричное шифрование данных алгоритмом ChaCha20."""

import os

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms


def generate_sym_key() -> bytes:
    """Генерирует случайный 256-битный ключ."""
    print("Ключ для симметричного шифрования создан")
    return os.urandom(32)


def generate_nonce() -> bytes:
    """Генерирует случайный 16-байтный nonce для ChaCha20."""
    return os.urandom(16)


def serialize_nonce(nonce: bytes) -> bytes:
    """Проверяет длину nonce перед сохранением."""
    if len(nonce) != 16:
        raise ValueError(f"Nonce должен быть 16 байт, получено {len(nonce)}")
    return nonce


def deserialize_nonce(data: bytes) -> bytes:
    """Извлекает nonce из начала зашифрованных данных."""
    if len(data) < 16:
        raise ValueError(f"Недостаточно данных для извлечения nonce: {len(data)} байт")
    return data[:16]


def encryption_data(data: bytes, key: bytes) -> bytes:
    """Возвращает nonce и данные, зашифрованные алгоритмом ChaCha20."""
    if len(key) != 32:
        raise ValueError(f"Ключ должен быть 32 байта, получено {len(key)}")
    nonce = generate_nonce()
    cipher = Cipher(algorithms.ChaCha20(key, nonce), mode=None)
    encryptor = cipher.encryptor()
    e_data = encryptor.update(data) + encryptor.finalize()
    print("Данные при помощи симметричного ключа успешно зашифрованы")
    return serialize_nonce(nonce) + e_data


def decryption_data(data: bytes, key: bytes) -> bytes:
    """Расшифровывает данные с использованием nonce и симметричного ключа."""
    if len(key) != 32:
        raise ValueError(f"Ключ должен быть 32 байта, получено {len(key)}")
    nonce = deserialize_nonce(data)
    cipher_data = data[16:]
    cipher = Cipher(algorithms.ChaCha20(key, nonce), mode=None)
    decryptor = cipher.decryptor()
    d_data = decryptor.update(cipher_data) + decryptor.finalize()
    print("Данные при помощи симметричного ключа успешно дешифрованы")
    return d_data
