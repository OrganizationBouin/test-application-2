# test-application-2
Demonstrate centralized guardrails across multiple application repositories

## Word counter

A small command-line application that counts the number of words in a text.
It requires Python 3 and uses only the standard library.

- `word_counter.py` – application logic (`count_words`)
- `cli.py` – command-line interface
- `tests/` – unit tests

Words are separated by any amount of whitespace (spaces, tabs, newlines).
Empty or whitespace-only input counts as 0 words.

### Running the application

Pass the text as arguments:

```sh
python3 cli.py "The quick   brown fox"
# 4
```

Or pipe text through standard input:

```sh
echo "Hello world" | python3 cli.py
# 2
python3 cli.py < some_file.txt
```

### Running the tests

From the repository root:

```sh
python3 -m unittest discover -s tests -t . -v
```
Central Guardrails integration test.
Central policy propagation verification.
