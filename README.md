# wcount

A lightweight Python command-line utility that counts how often each word appears in the arguments passed to it and prints the results sorted from lowest to highest frequency.

## Requirements

- Python 3.6+ (uses f-strings and the standard library `argparse` module)

## Usage

```bash
wcount.py [-h] [-i] words [words ...]


### Arguments & Flags

| Flag / Argument | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `words` | `str` (1 or more) | Yes | One or more words to count. |
| `-i` | Flag (`store_true`) | No | Ignore letter case by converting words to lowercase before counting. |
| `-h`, `--help` | Flag | No | Show help message and exit. |

## Examples

### 1. Case-sensitive counting (default)

```bash
python word_tally.py apple banana Apple cherry banana apple
```

Output:

```text
1 banana
1 cherry
1 Apple
3 apple
```

### 2. Case-insensitive counting with `-i`

```bash
python word_tally.py -i apple banana Apple cherry banana apple
```

Output:

```text
1 cherry
2 banana
3 apple
```

## Notes on Behavior

* **Sorting order:** Output is sorted in ascending order by count (`lowest` to `highest`). Ties keep their relative dictionary insertion order.
* **Quoted phrases:** Multi-word phrases passed in quotes (for example, `"hello world"`) are treated as a single token rather than split on spaces.
* **Unused import:** `sys` is currently imported in the script but is not used.

## Source Code

```python
import argparse
import sys


def main():
    count = {}
    parser = argparse.ArgumentParser(description="Finding distinct command-line arguments")
    parser.add_argument("-i", action="store_true", help="if ignoring case")
    parser.add_argument("words", nargs="+", type=str, help="words")

    args = parser.parse_args()

    for i in args.words:
        if args.i == True:
            i = str(i).lower()
            count[i] = count.get(i, 0) + 1
        else:
            count[i] = count.get(i, 0) + 1

    for index, (key, value) in enumerate(sorted(count.items(), key=lambda item: item[1])):
        print(f"{value} {key}")


if __name__ == "__main__":
    main()
```

---

## PyPI Name Ideas & Notes

Live PyPI availability is not checked here; verify names directly on **pypi.org** or with `pip index versions <package-name>` before publishing.

### Descriptive & CLI-focused

* `wordfreq-cli`
* `argcount`
* `wordtally`
* `cli-wordcount`
* `token-tally`

### Short & Catchy

* `tallywords`
* `wcount`
* `freqcli`
* `wordhist`
* `countargs`

### Distinct / Less Common

* `arg-tally`
* `distinct-args`
* `caseless-wordcount`
* `sorted-wordcount`
* `argfreq`

### Quick Tip Before Packaging

* Hyphens (`-`) and underscores (`_`) normalize to the same package name on PyPI (for example, `word-tally` and `word_tally` collide), while Python import names use underscores.
* In the current loop, both branches of `if args.i == True:` perform the same increment; normalizing once before updating `count` simplifies the logic.

