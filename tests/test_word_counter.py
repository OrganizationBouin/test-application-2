import io
import unittest
from contextlib import redirect_stdout

from cli import main
from word_counter import count_words


class CountWordsTests(unittest.TestCase):
    def test_single_word(self):
        self.assertEqual(count_words("hello"), 1)

    def test_normal_sentence(self):
        self.assertEqual(count_words("The quick brown fox jumps"), 5)

    def test_punctuation_attached_to_words(self):
        self.assertEqual(count_words("Hello, world! How are you?"), 5)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_none(self):
        self.assertEqual(count_words(None), 0)

    def test_whitespace_only(self):
        self.assertEqual(count_words("   \t\n  "), 0)

    def test_multiple_spaces_between_words(self):
        self.assertEqual(count_words("one    two     three"), 3)

    def test_leading_and_trailing_whitespace(self):
        self.assertEqual(count_words("   padded text   "), 2)

    def test_mixed_whitespace_characters(self):
        self.assertEqual(count_words("one\ttwo\nthree\r\nfour  \t five"), 5)

    def test_unicode_words(self):
        self.assertEqual(count_words("blåbær og jordbær"), 3)


class CliTests(unittest.TestCase):
    def run_cli(self, argv, stdin_text=""):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(argv, stdin=io.StringIO(stdin_text))
        return code, out.getvalue().strip()

    def test_text_from_arguments(self):
        self.assertEqual(self.run_cli(["hello", "big  world"]), (0, "3"))

    def test_text_from_stdin(self):
        self.assertEqual(self.run_cli([], "line one\nline   two\n"), (0, "4"))

    def test_empty_stdin(self):
        self.assertEqual(self.run_cli([], ""), (0, "0"))


if __name__ == "__main__":
    unittest.main()
