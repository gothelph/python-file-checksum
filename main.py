"""Вычислить или проверить SHA-256 файла."""

import argparse
import hashlib
import re
from pathlib import Path


def checksum(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(128 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Контрольная сумма SHA-256")
    parser.add_argument("file", type=Path, metavar="ФАЙЛ")
    parser.add_argument("--expect", help="контрольная сумма для сравнения")
    args = parser.parse_args()

    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("Укажите 64 шестнадцатеричных символа.")

    try:
        result = checksum(args.file)
    except OSError as exc:
        parser.exit(1, f"Не удалось прочитать файл: {exc}\n")

    print(result)
    if args.expect is not None:
        if result != args.expect.lower():
            parser.exit(1, "Контрольная сумма не совпала.\n")
        print("Контрольная сумма совпала.")


if __name__ == "__main__":
    main()
