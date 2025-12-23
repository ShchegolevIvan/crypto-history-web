from __future__ import annotations
import math

# Алфавиты (включая Ё/ё)
RU_UPPER = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
RU_LOWER = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
EN_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
EN_LOWER = "abcdefghijklmnopqrstuvwxyz"


def _shift_char(ch: str, alphabet: str, shift: int, encrypt: bool) -> str | None:
    idx = alphabet.find(ch)
    if idx == -1:
        return None
    n = len(alphabet)
    if encrypt:
        return alphabet[(idx + shift) % n]
    return alphabet[(idx - (shift % n) + n) % n]


def gronsfeld_transform(text: str, digit_key: str, encrypt: bool) -> str:
    if not digit_key or any(c < "0" or c > "9" for c in digit_key):
        raise ValueError("Ключ Гронсфельда должен быть непустой строкой цифр 0-9.")

    out = []
    ki = 0

    for ch in text:
        shift = ord(digit_key[ki % len(digit_key)]) - ord("0")

        mapped = (
            _shift_char(ch, RU_UPPER, shift, encrypt)
            or _shift_char(ch, RU_LOWER, shift, encrypt)
            or _shift_char(ch, EN_UPPER, shift, encrypt)
            or _shift_char(ch, EN_LOWER, shift, encrypt)
        )

        if mapped is None:
            out.append(ch)
        else:
            out.append(mapped)
            ki += 1  # ключ двигаем только если шифровали букву

    return "".join(out)


def gronsfeld_encrypt(text: str, digit_key: str) -> str:
    return gronsfeld_transform(text, digit_key, True)


def gronsfeld_decrypt(text: str, digit_key: str) -> str:
    return gronsfeld_transform(text, digit_key, False)


PAD = "•"  # паддинг-символ (можешь заменить на 'X' или '_' если хочешь)


def _col_order(keyword: str) -> list[int]:
    # стабильная сортировка: сначала по символу, затем по исходной позиции
    return [i for i, _ in sorted(enumerate(keyword), key=lambda x: (x[1], x[0]))]


def keyword_table_encrypt(text: str, keyword: str) -> str:
    keyword = keyword.strip()
    if not keyword or any(ch.isspace() for ch in keyword):
        raise ValueError("Ключевое слово не должно быть пустым и не должно содержать пробелы.")

    cols = len(keyword)
    rows = math.ceil(len(text) / cols) if cols else 0
    total = rows * cols
    padded = text + PAD * (total - len(text))

    # заполняем таблицу по строкам
    grid = [list(padded[r * cols:(r + 1) * cols]) for r in range(rows)]
    order = _col_order(keyword)

    # читаем по столбцам в ключевом порядке
    out = []
    for c in order:
        for r in range(rows):
            out.append(grid[r][c])
    return "".join(out)


def keyword_table_decrypt(ciphertext: str, keyword: str, trim_padding: bool = True) -> str:
    keyword = keyword.strip()
    if not keyword or any(ch.isspace() for ch in keyword):
        raise ValueError("Ключевое слово не должно быть пустым и не должно содержать пробелы.")

    cols = len(keyword)
    if cols == 0 or len(ciphertext) % cols != 0:
        raise ValueError("Длина шифртекста должна делиться на длину ключа (табличная схема).")

    rows = len(ciphertext) // cols
    grid = [[""] * cols for _ in range(rows)]
    order = _col_order(keyword)

    # заполняем таблицу по столбцам в ключевом порядке
    k = 0
    for c in order:
        for r in range(rows):
            grid[r][c] = ciphertext[k]
            k += 1

    # читаем по строкам
    plain = "".join("".join(row) for row in grid)
    return plain.rstrip(PAD) if trim_padding else plain
