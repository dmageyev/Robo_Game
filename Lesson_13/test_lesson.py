import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from shutil import copytree

from main import ALPHABET, DATA, KEY, FrequencyCracker, SubstitutionCipher, TextAnalyzer


LESSON_DIR = Path(__file__).resolve().parent


class CodeBlocks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.capture = False

    def handle_starttag(self, tag, attrs):
        if tag == "code" and "data-student-code" in dict(attrs):
            self.parts.append("")
            self.capture = True

    def handle_data(self, data):
        if self.capture:
            self.parts[-1] += data

    def handle_endtag(self, tag):
        if tag == "code":
            self.capture = False


class LessonTests(unittest.TestCase):
    def test_cipher_roundtrip_and_key_validation(self):
        cipher = SubstitutionCipher(KEY)
        text = "Ґанок, їжак, Єва та Івась! 123 English 😀"
        encrypted = cipher.encrypt(text)
        self.assertNotEqual(encrypted, text)
        self.assertTrue(encrypted.endswith("! 123 English 😀"))
        self.assertEqual(cipher.decrypt(encrypted), text)
        with self.assertRaises(ValueError):
            SubstitutionCipher("А" * 33)

    def test_frequencies_are_ukrainian_and_sorted(self):
        frequencies = TextAnalyzer().frequencies("Ґґ їЇ Іі єЄ а! A ß")
        self.assertEqual(dict((letter, count) for count, letter in frequencies),
                         {"Ґ": 2, "Ї": 2, "І": 2, "Є": 2, "А": 1})
        self.assertEqual(frequencies[-1], (1, "А"))
        with self.assertRaises(ValueError):
            TextAnalyzer().frequencies("123 English!")

    def test_guess_is_bijective_and_undo_restores_it(self):
        cracker = FrequencyCracker()
        cracker.suggest("ААБ", "оон")
        self.assertEqual(set(cracker.mapping), set(ALPHABET))
        self.assertEqual(set(cracker.mapping.values()), set(ALPHABET))
        previous = cracker.candidate("ААБ")
        cracker.swap("А", "Б")
        self.assertNotEqual(cracker.candidate("ААБ"), previous)
        self.assertTrue(cracker.undo())
        self.assertEqual(cracker.candidate("ААБ"), previous)
        self.assertFalse(cracker.undo())
        with self.assertRaises(ValueError):
            cracker.swap("", "А")

    def test_reference_text_is_long_and_ciphertext_is_ukrainian(self):
        reference = (DATA / "stats_text.txt").read_text(encoding="utf-8")
        ciphertext = (DATA / "ciphertext.txt").read_text(encoding="utf-8")
        self.assertGreaterEqual(len(reference), 5000)
        self.assertGreater(len(TextAnalyzer().frequencies(ciphertext)), 10)

    def test_project_assembled_from_slides_runs_with_only_starter(self):
        parser = CodeBlocks()
        parser.feed((LESSON_DIR / "Presentation.html").read_text(encoding="utf-8"))
        assembled = "\n\n".join(parser.parts) + "\n"
        self.assertEqual(len(assembled.splitlines()), 80)
        self.assertEqual(assembled, (LESSON_DIR / "main.py").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            copytree(DATA, project / "starter")
            (project / "main.py").write_text(assembled, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-B", str(project / "main.py")],
                capture_output=True, text=True, check=True,
            )
        self.assertIn("Перевірка: True", result.stdout)
        self.assertIn("Частоти:", result.stdout)
        self.assertIn("Кандидат:", result.stdout)


if __name__ == "__main__":
    unittest.main()
