# CLI Number Pattern Generator (`cognifyz-task2-number-patterns`)

A Python command-line tool that generates loop-driven number patterns for a user-specified row count `N` (`1 <= N <= 25`), with strict input validation and width-aware nested-loop alignment.

## Supported Patterns

| Key | Pattern Name | Description |
| --- | --- | --- |
| `pyramid` | Centered Number Pyramid | Symmetric palindromic pyramid rising from `1` to the row index and back. |
| `floyd` | Floyd's Triangle | Sequential natural numbers arranged in right-aligned triangular rows. |
| `inverted` | Inverted Number Triangle | Descending row lengths counting from `1` up to the remaining row width. |
| `diamond` | Number Diamond | Mirrored palindromic pyramid forming a centered diamond of `2N - 1` rows. |

## Project Structure

```text
cognifyz-task2-number-patterns/
├── main.py                  # Top-level CLI entry point
├── src/
│   ├── __init__.py          # Package exports
│   ├── patterns.py          # Nested-loop pattern generators & input validation
│   └── cli.py               # Interactive menu & argparse CLI
├── tests/
│   ├── __init__.py
│   └── test_patterns.py     # Automated unittest suite
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10+ (standard library only, no third-party dependencies).

## Usage

### Interactive Mode

Run without arguments to launch the interactive menu:

```bash
python main.py
```

### Non-Interactive CLI Mode

Generate a specific pattern:

```bash
python main.py --pattern pyramid --rows 5
python main.py -p floyd -n 5
python main.py -p inverted -n 5
python main.py -p diamond -n 5
```

Generate all patterns at once:

```bash
python main.py -p all -n 5
```

List available patterns:

```bash
python main.py --list
```

### Input Validation

- `N` must be a whole integer between `1` and `25` inclusive.
- Non-integer strings, empty inputs, booleans, floats, zero, negative numbers, and values above `25` are rejected with descriptive error messages.
- In interactive mode, invalid selections or row counts re-prompt cleanly; in CLI mode, invalid arguments exit with a non-zero status code.

## Example Outputs

### `python main.py -p all -n 5`

```text
=== Centered Number Pyramid (N = 5) ===
        1
      1 2 1
    1 2 3 2 1
  1 2 3 4 3 2 1
1 2 3 4 5 4 3 2 1

=== Floyd's Triangle (N = 5) ===
 1
 2  3
 4  5  6
 7  8  9 10
11 12 13 14 15

=== Inverted Number Triangle (N = 5) ===
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1

=== Number Diamond (N = 5) ===
        1
      1 2 1
    1 2 3 2 1
  1 2 3 4 3 2 1
1 2 3 4 5 4 3 2 1
  1 2 3 4 3 2 1
    1 2 3 2 1
      1 2 1
        1
```

## Running Automated Tests

```bash
python -m unittest discover -s tests -v
```
