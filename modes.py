"""Режимы генерации ключей, шифрования и дешифрования файлов."""

import asymmetrical
import rw
import symmetrical


def generate_key_mode(en_sym_path: str, private_path: str) -> None:
    """Генерирует и сохраняет RSA-ключ и зашифрованный симметричный ключ."""
    sym_key = symmetrical.generate_sym_key()
    private_key, public_key = asymmetrical.generate_rsa_keys()
    en_sym_key = asymmetrical.encrypt_sym_key(sym_key, public_key)
    rw.save_binary(en_sym_path, en_sym_key)
    rw.save_private_key(private_path, private_key)
    print("Ключи сгенерированы и сохранены")


def encrypt_data_mode(
    input_path: str, output_path: str, sym_path: str, private_path: str
) -> None:
    """Шифрует файл с использованием ранее созданных ключей."""
    private_key = rw.open_private_key(private_path)
    enc_sym_key = rw.open_binary(sym_path)
    sym_key = asymmetrical.decrypt_sym_key(enc_sym_key, private_key)
    d_data = rw.open_binary(input_path)
    e_data = symmetrical.encryption_data(d_data, sym_key)
    rw.save_binary(output_path, e_data)
    print("Данные успешно зашифрованы")


def decrypt_data_mode(
    input_path: str, output_path: str, sym_path: str, private_path: str
) -> None:
    """Расшифровывает файл с использованием ранее созданных ключей."""
    private_key = rw.open_private_key(private_path)
    enc_sym_key = rw.open_binary(sym_path)
    sym_key = asymmetrical.decrypt_sym_key(enc_sym_key, private_key)
    e_data = rw.open_binary(input_path)
    d_data = symmetrical.decryption_data(e_data, sym_key)
    rw.save_binary(output_path, d_data)
    print("Данные успешно расшифрованы")


def encrypt_data_all_mode(
    en_sym_path: str, private_path: str, input_path: str, output_path: str
) -> None:
    """Генерирует ключи и шифрует данные за один проход."""
    sym_key = symmetrical.generate_sym_key()
    private_key, public_key = asymmetrical.generate_rsa_keys()
    en_sym_key = asymmetrical.encrypt_sym_key(sym_key, public_key)
    rw.save_binary(en_sym_path, en_sym_key)
    rw.save_private_key(private_path, private_key)
    d_data = rw.open_binary(input_path)
    e_data = symmetrical.encryption_data(d_data, sym_key)
    rw.save_binary(output_path, e_data)
    print("Ключи созданы, данные зашифрованы")
