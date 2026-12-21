from pathlib import Path
import subprocess
import sys
import unittest

from src.main import analyze_text


SCRIPT = Path(__file__).resolve().parents[1] / "src" / "main.py"


class AnalyzeTextTests(unittest.TestCase):
    def test_counts_repeated_words_regardless_of_case(self):
        self.assertEqual(analyze_text("Кот кот пёс"), (3, {"кот": 2, "пёс": 1}))

    def test_splits_on_whitespace_and_keeps_punctuation(self):
        self.assertEqual(analyze_text("  кот,\tкот\nкот, "), (3, {"кот,": 2, "кот": 1}))

    def test_rejects_empty_or_whitespace_only_input(self):
        for text in ("", " \t\n"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "введите непустой текст"):
                    analyze_text(text)


class CommandLineTests(unittest.TestCase):
    def run_program(self, *args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT), *args],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def test_prints_word_count_and_frequencies(self):
        result = self.run_program("Пёс кот пёс")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Всего слов: 3\nпёс: 2\nкот: 1\n")
        self.assertEqual(result.stderr, "")

    def test_reports_invalid_input(self):
        result = self.run_program("   ")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "Ошибка: введите непустой текст.\n")

    def test_shows_how_to_run_when_argument_is_missing(self):
        result = self.run_program()
        self.assertEqual(result.returncode, 2)
        self.assertIn('python src/main.py "Кот кот пёс"', result.stderr)
