"""Консольная проверка паролей."""

from getpass import getpass

from password_checker import (
    find_passwords,
    is_strong_password,
    password_errors,
)
from web_reader import fetch_webpage, read_text_file


def check_entered_password() -> None:
    """Запрашивает пароль и выводит результат."""
    password = getpass("Введите пароль (ввод скрыт): ")
    errors = password_errors(password)

    if is_strong_password(password):
        print("Пароль соответствует критериям.")
    else:
        print("Пароль не соответствует критериям:")
        for error in errors:
            print(f"- {error}")


def show_found_passwords(text: str) -> None:
    """Выводит найденные совпадения."""
    passwords = find_passwords(text)
    if not passwords:
        print("Подходящие строки не найдены.")
        return

    print(f"Найдено подходящих строк: {len(passwords)}")
    for password in passwords:
        print(f"- {password}")


def search_in_file() -> None:
    """Ищет строки в локальном файле."""
    file_path = input("Путь к TXT или HTML-файлу: ").strip().strip('"')
    show_found_passwords(read_text_file(file_path))


def search_on_webpage() -> None:
    """Ищет строки на публичной веб-странице."""
    url = input("URL публичной страницы: ").strip()
    show_found_passwords(fetch_webpage(url))


def main() -> None:
    """Главный цикл программы."""
    print("Проверка надёжности паролей")
    print("Критерии: 8-64 символа, буквы разного регистра,")
    print("цифра, специальный символ, без пробелов.")
    print("Не ищите реальные чужие пароли.")

    while True:
        print("\nМеню")
        print("1. Проверить введённый пароль")
        print("2. Найти пароли в локальном файле")
        print("3. Найти пароли на веб-странице по URL")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()

        try:
            if choice == "1":
                check_entered_password()
            elif choice == "2":
                search_in_file()
            elif choice == "3":
                search_on_webpage()
            elif choice == "0":
                print("Работа завершена.")
                break
            else:
                print("Нет такого пункта меню.")
        except (ValueError, OSError) as error:
            print(f"Ошибка: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nРабота прервана пользователем.")
            break


if __name__ == "__main__":
    main()
