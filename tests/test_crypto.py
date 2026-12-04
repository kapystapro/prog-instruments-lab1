"""Проверки исходных алгоритмов и файловых режимов."""

import json
import tempfile
import unittest
from pathlib import Path

import asymmetrical
import modes
import rw
import symmetrical


class SymmetricTests(unittest.TestCase):
    def test_roundtrip(self) -> None:
        key = symmetrical.generate_sym_key()
        original = b"Example\x00\xff"
        encrypted = symmetrical.encryption_data(original, key)
        self.assertEqual(len(encrypted), len(original) + 16)
        self.assertEqual(symmetrical.decryption_data(encrypted, key), original)

    def test_empty_data(self) -> None:
        key = symmetrical.generate_sym_key()
        self.assertEqual(
            symmetrical.decryption_data(symmetrical.encryption_data(b"", key), key),
            b"",
        )

    def test_invalid_key(self) -> None:
        with self.assertRaises(ValueError):
            symmetrical.encryption_data(b"data", b"short")

    def test_invalid_nonce(self) -> None:
        with self.assertRaises(ValueError):
            symmetrical.deserialize_nonce(b"short")


class AsymmetricTests(unittest.TestCase):
    def test_key_roundtrip(self) -> None:
        private, public = asymmetrical.generate_rsa_keys()
        key = symmetrical.generate_sym_key()
        encrypted = asymmetrical.encrypt_sym_key(key, public)
        self.assertEqual(asymmetrical.decrypt_sym_key(encrypted, private), key)

    def test_public_key_io(self) -> None:
        _, public = asymmetrical.generate_rsa_keys()
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "public.pem")
            rw.save_public_key(path, public)
            self.assertEqual(
                rw.open_public_key(path).public_numbers(), public.public_numbers()
            )


class FileTests(unittest.TestCase):
    def test_file_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.bin"
            encrypted = root / "encrypted.bin"
            restored = root / "restored.bin"
            sym = root / "keys" / "sym.key"
            private = root / "keys" / "private.pem"
            source.write_bytes(b"Lab 1 quality checks")
            modes.encrypt_data_all_mode(
                str(sym), str(private), str(source), str(encrypted)
            )
            modes.decrypt_data_mode(
                str(encrypted), str(restored), str(sym), str(private)
            )
            self.assertEqual(source.read_bytes(), restored.read_bytes())

    def test_invalid_json(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "path.json"
            path.write_text(json.dumps({"private_key": 123}), encoding="utf-8")
            with self.assertRaises(ValueError):
                rw.open_json(str(path))
