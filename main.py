"""Интерфейс командной строки для работы с шифрованием."""

import argparse
from dataclasses import dataclass

import modes
import rw

JSON_FILE = "path.json"


@dataclass
class Arguments:
    """Типизированные аргументы командной строки."""

    path: str
    mode: int
    input: str | None
    output: str | None
    sym_key: str | None
    priv_key: str | None


def args_parse() -> Arguments:
    """Парсит аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="Encrypt-decrypt data", description="Encrypt-decrypt data, generate keys"
    )
    parser.add_argument(
        "-j", "--path", default=JSON_FILE, type=str, help="Use your json"
    )
    parser.add_argument(
        "-m",
        "--mode",
        type=int,
        choices=(1, 2, 3, 4),
        required=True,
        help="1: generate keys; 2: encrypt; 3: decrypt; 4: generate keys and encrypt",
    )
    parser.add_argument("-i", "--input", type=str, help="input data file")
    parser.add_argument("-o", "--output", type=str, help="output data file")
    parser.add_argument("-s", "--sym_key", type=str, help="file for symmetrical key")
    parser.add_argument("-p", "--priv_key", type=str, help="file for private key")
    args = parser.parse_args()
    return Arguments(
        path=args.path,
        mode=args.mode,
        input=args.input,
        output=args.output,
        sym_key=args.sym_key,
        priv_key=args.priv_key,
    )


def main() -> None:
    """Выбирает режим работы и передаёт пути соответствующей функции."""
    args = args_parse()
    path = rw.open_json(args.path)
    private_key_path = args.priv_key or path["private_key"]
    sym_key_path = args.sym_key or path["sym_key"]
    e_path = path["encrypted_file"]
    d_path = path["decrypted_file"]
    match args.mode:
        case 1:
            modes.generate_key_mode(sym_key_path, private_key_path)
        case 2:
            modes.encrypt_data_mode(
                args.input or d_path,
                args.output or e_path,
                sym_key_path,
                private_key_path,
            )
        case 3:
            modes.decrypt_data_mode(
                args.input or e_path,
                args.output or d_path,
                sym_key_path,
                private_key_path,
            )
        case 4:
            modes.encrypt_data_all_mode(
                sym_key_path,
                private_key_path,
                args.input or d_path,
                args.output or e_path,
            )


if __name__ == "__main__":
    main()
