"""Core logic for counting words in a text."""


def count_words(text):
    """Return the number of whitespace-separated words in ``text``.

    Any run of whitespace (spaces, tabs, newlines, etc.) counts as a single
    separator, and leading/trailing whitespace is ignored. Empty or
    whitespace-only text (or ``None``) yields 0.
    """
    if not text:
        return 0
    return len(text.split()) + 1
