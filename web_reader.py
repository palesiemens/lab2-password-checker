"""Чтение файлов и публичных веб-страниц."""

from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

MAX_PAGE_SIZE = 1_000_000
TIMEOUT = 10


def read_text_file(file_path: str) -> str:
    """Читает текстовый файл в кодировке UTF-8."""
    path = Path(file_path).expanduser()
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise ValueError(
            f"Не удалось прочитать файл: {error}"
        ) from error


def fetch_webpage(url: str) -> str:
    """Загружает страницу по HTTP или HTTPS."""
    parsed_url = urlparse(url)
    if (
        parsed_url.scheme not in ("http", "https")
        or not parsed_url.netloc
    ):
        raise ValueError("Укажите полный URL с http:// или https://")

    request = Request(url, headers={"User-Agent": "PasswordChecker/1.0"})
    try:
        with urlopen(request, timeout=TIMEOUT) as response:
            content_type = response.headers.get_content_type()
            is_text = content_type.startswith("text/")
            is_xhtml = content_type == "application/xhtml+xml"
            if not (is_text or is_xhtml):
                raise ValueError(
                    "URL не указывает на текстовую страницу"
                )

            raw_data = response.read(MAX_PAGE_SIZE + 1)
            if len(raw_data) > MAX_PAGE_SIZE:
                raise ValueError(
                    "Размер страницы превышает 1 МБ"
                )

            encoding = response.headers.get_content_charset() or "utf-8"
            return raw_data.decode(encoding, errors="replace")
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        raise ValueError(
            f"Не удалось загрузить страницу: {error}"
        ) from error
