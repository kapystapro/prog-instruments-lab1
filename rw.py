"""Чтение и запись ключей, бинарных данных и JSON-конфигурации."""

import json
from pathlib import Path
from typing import TypedDict

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa


class ProjectPaths(TypedDict):
    """Обязательные пути из файла конфигурации."""

    private_key: str
    sym_key: str
    encrypted_file: str
    decrypted_file: str


def check_file(path: str) -> None:
    """Создаёт родительскую директорию при необходимости."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)


def save_private_key(path: str, key: rsa.RSAPrivateKey) -> None:
    """Сохраняет приватный RSA-ключ в PEM без пароля."""
    save_binary(
        path,
        key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption(),
        ),
    )


def save_public_key(path: str, key: rsa.RSAPublicKey) -> None:
    """Сохраняет открытый RSA-ключ в PEM."""
    save_binary(
        path,
        key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ),
    )


def open_private_key(path: str) -> rsa.RSAPrivateKey:
    """Загружает приватный ключ и проверяет, что это RSA."""
    key = serialization.load_pem_private_key(open_binary(path), password=None)
    if not isinstance(key, rsa.RSAPrivateKey):
        raise ValueError("Ожидался приватный RSA-ключ")
    return key


def open_public_key(path: str) -> rsa.RSAPublicKey:
    """Загружает публичный ключ и проверяет, что это RSA."""
    key = serialization.load_pem_public_key(open_binary(path))
    if not isinstance(key, rsa.RSAPublicKey):
        raise ValueError("Ожидался публичный RSA-ключ")
    return key


def open_binary(path: str) -> bytes:
    """Читает файл в бинарном режиме."""
    return Path(path).read_bytes()


def save_binary(path: str, data: bytes) -> None:
    """Записывает бинарные данные в файл."""
    check_file(path)
    Path(path).write_bytes(data)


def _get_path(data: object, key: str) -> str:
    """Проверяет наличие строкового пути в JSON."""
    if not isinstance(data, dict):
        raise ValueError("JSON должен содержать объект")
    value: object = data.get(key)
    if not isinstance(value, str):
        raise ValueError(f"Поле {key} должно быть строкой")
    return value


def open_json(path: str) -> ProjectPaths:
    """Загружает и проверяет пути из JSON-конфигурации."""
    data: object = json.loads(Path(path).read_text(encoding="utf-8"))
    return {
        "private_key": _get_path(data, "private_key"),
        "sym_key": _get_path(data, "sym_key"),
        "encrypted_file": _get_path(data, "encrypted_file"),
        "decrypted_file": _get_path(data, "decrypted_file"),
    }
