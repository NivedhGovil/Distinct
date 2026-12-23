# args-count

A lightweight Python command-line utility that counts how often each word appears in the arguments passed to it and prints the results sorted from lowest to highest frequency.

## Requirements

- Python 3.6+ (uses f-strings and the standard library `argparse` module)

## Usage

```bash
args-count.py [-h] [-i] words [words ...]


### Arguments & Flags

| Flag / Argument | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `words` | `str` (1 or more) | Yes | One or more words to count. |
| `-i`, `--ignore-case` | Flag (`store_true`) | No | Ignore letter case by converting words to lowercase before counting. |
| `-r`, `--reverse` | Flag (`store_true`) | No | Sort in descending order (highest to lowest count) instead of ascending. |
| `--json` | Flag (`store_true`) | No | Print the sorted word counts as formatted JSON. |
| `--a` | Flag (`store_true`) | No | Print the number of distinct words after the output. |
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

### Descending sort with -r and distinct count with --a

```
python args_count.py -i -r --a apple banana Apple cherry banana apple
```

Output:
```
3 apple
2 banana
1 cherry
```

### JSON output with --json

```bash
python args_count.py -i --json apple banana Apple cherry banana apple
```
Output: 
```json
{
  "cherry": 1,
  "banana": 2,
  "apple": 3
}
```

## Notes on Behavior

* **Sorting order:** Output is sorted in ascending order by count (`lowest` to `highest`). Ties keep their relative dictionary insertion order.
* **Quoted phrases:** Multi-word phrases passed in quotes (for example, `"hello world"`) are treated as a single token rather than split on spaces.

