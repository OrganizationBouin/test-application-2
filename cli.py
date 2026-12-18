"""Command-line interface for the word counter."""

import argparse
import sys

from word_counter import count_words


def main(argv=None, stdin=None):
    parser = argparse.ArgumentParser(
        description="Count the number of words in a text. "
        "If no text is given as arguments, it is read from standard input."
    )
    parser.add_argument("text", nargs="*", help="text to count words in")
    args = parser.parse_args(argv)

    if args.text:
        text = " ".join(args.text)
    else:
        text = (stdin or sys.stdin).read()

    print(count_words(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
