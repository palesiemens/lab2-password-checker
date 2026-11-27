"""Проверка паролей регулярными выражениями."""

import re

MIN_LENGTH = 8
MAX_LENGTH = 64
SPECIAL_CHARS = r"!@#$%^&*()_+\-=\[\]{};:,.?/\\|~"
ALLOWED_CHARS = rf"A-Za-z0-9{SPECIAL_CHARS}"

PASSWORD_RE = re.compile(
    rf"(?=.{{{MIN_LENGTH},{MAX_LENGTH}}}\Z)"
    r"(?=.*[a-z])"
    r"(?=.*[A-Z])"
    r"(?=.*\d)"
    rf"(?=.*[{SPECIAL_CHARS}])"
    rf"[{ALLOWED_CHARS}]+\Z"
)

SEARCH_RE = re.compile(
    rf"(?<![{ALLOWED_CHARS}])"
    rf"(?=[{ALLOWED_CHARS}]{{{MIN_LENGTH},{MAX_LENGTH}}}"
    rf"(?![{ALLOWED_CHARS}]))"
    rf"(?=[{ALLOWED_CHARS}]*[a-z])"
    rf"(?=[{ALLOWED_CHARS}]*[A-Z])"
    rf"(?=[{ALLOWED_CHARS}]*\d)"
    rf"(?=[{ALLOWED_CHARS}]*[{SPECIAL_CHARS}])"
    rf"[{ALLOWED_CHARS}]{{{MIN_LENGTH},{MAX_LENGTH}}}"
)


def password_errors(password: str) -> list[str]:
    """Возвращает список ошибок проверки пароля."""
    errors = []

    if len(password) < MIN_LENGTH:
        errors.append(
            f"Минимальная длина - {MIN_LENGTH} символов"
        )
    if len(password) > MAX_LENGTH:
        errors.append(
            f"Максимальная длина - {MAX_LENGTH} символов"
        )
    if any(char.isspace() for char in password):
        errors.append("Пробелы запрещены")
    if not re.search(r"[a-z]", password):
        errors.append("Добавьте строчную латинскую букву")
    if not re.search(r"[A-Z]", password):
        errors.append("Добавьте заглавную букву латиницы")
    if not re.search(r"\d", password):
        errors.append("Добавьте цифру")
    if not re.search(rf"[{SPECIAL_CHARS}]", password):
        errors.append("Добавьте специальный символ")

    if not errors and not PASSWORD_RE.fullmatch(password):
        errors.append("Пароль не соответствует формату")

    return errors


def is_strong_password(password: str) -> bool:
    """Проверяет пароль по критериям работы."""
    return not password_errors(password)


def find_passwords(text: str) -> list[str]:
    """Ищет подходящие строки без повторов."""
    found = SEARCH_RE.findall(text)
    return list(dict.fromkeys(found))
