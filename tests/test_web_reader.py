"""Тесты чтения файлов и загрузки страниц."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from web_reader import fetch_webpage, read_text_file


class FakeHeaders:
    def get_content_type(self):
        return "text/html"

    def get_content_charset(self):
        return "utf-8"


class FakeResponse:
    headers = FakeHeaders()

    def __init__(self, content):
        self.content = content

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self, size=-1):
        return self.content[:size]


class WebReaderTests(unittest.TestCase):
    def test_reads_utf8_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            path.write_text("Тестовая строка", encoding="utf-8")
            self.assertEqual(read_text_file(str(path)), "Тестовая строка")

    def test_missing_file_returns_clear_error(self):
        with self.assertRaises(ValueError):
            read_text_file("missing_file_for_lab2.txt")

    def test_rejects_invalid_url_scheme(self):
        with self.assertRaises(ValueError):
            fetch_webpage("file:///etc/passwd")

    @patch("web_reader.urlopen")
    def test_downloads_text_page(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse(b"<html>Example</html>")
        self.assertEqual(
            fetch_webpage("https://example.com"),
            "<html>Example</html>",
        )

