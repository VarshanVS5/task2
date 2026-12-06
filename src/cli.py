"""Command-line interface for the number pattern generator."""

from __future__ import annotations

import argparse
import sys
from typing import Callable, Sequence

from .patterns import MAX_ROWS, MIN_ROWS, PATTERNS, generate_pattern, validate_rows


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for non-interactive and interactive CLI usage."""
    parser = argparse.ArgumentParser(
        prog="number-patterns",
        description="Generate loop-driven number patterns with accurate spacing and alignment.",
    )
    parser.add_argument(
        "-p",
        "--pattern",
        choices=[*PATTERNS.keys(), "all"],
        help="Pattern to generate (use 'all' to print every available pattern).",
    )
    parser.add_argument(
        "-n",
        "--rows",
        type=str,
        help=f"Number of rows N ({MIN_ROWS}..{MAX_ROWS}).",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all supported patterns and exit.",
    )
    return parser


def format_pattern_list() -> str:
    """Return a formatted overview of all available patterns."""
    lines = ["Available number patterns:"]
    for idx, spec in enumerate(PATTERNS.values(), start=1):
        lines.append(f"  {idx}. {spec.name} ({spec.key}) - {spec.description}")
    return "\n".join(lines)


def render_single(pattern_key: str, rows: int) -> str:
    """Render a titled pattern block."""
    spec = PATTERNS[pattern_key]
    body = generate_pattern(pattern_key, rows)
    header = f"=== {spec.name} (N = {rows}) ==="
    return f"{header}\n{body}"


def render_all(rows: int) -> str:
    """Render all supported patterns for the given row count."""
    blocks = [render_single(key, rows) for key in PATTERNS]
    return "\n\n".join(blocks)


def run_interactive(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Run an interactive menu loop until the user chooses to quit."""
    pattern_keys = list(PATTERNS.keys())
    output_fn("Number Pattern Generator")
    output_fn("=" * 24)

    while True:
        output_fn("\nChoose a pattern:")
        for idx, key in enumerate(pattern_keys, start=1):
            spec = PATTERNS[key]
            output_fn(f"  {idx}. {spec.name} ({key})")
        output_fn(f"  {len(pattern_keys) + 1}. All Patterns")
        output_fn("  q. Quit")

        try:
            choice = input_fn("\nEnter your choice: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            output_fn("\nGoodbye!")
            return 0

        if choice in {"q", "quit", "exit"}:
            output_fn("Goodbye!")
            return 0

        selected: str | None = None
        if choice.isdigit():
            index = int(choice)
            if 1 <= index <= len(pattern_keys):
                selected = pattern_keys[index - 1]
            elif index == len(pattern_keys) + 1:
                selected = "all"
        elif choice in PATTERNS or choice == "all":
            selected = choice

        if selected is None:
            output_fn("Invalid selection. Please enter a menu number, pattern name, or 'q' to quit.")
            continue

        while True:
            try:
                raw_rows = input_fn(f"Enter number of rows N ({MIN_ROWS}-{MAX_ROWS}): ")
            except (EOFError, KeyboardInterrupt):
                output_fn("\nGoodbye!")
                return 0

            try:
                rows = validate_rows(raw_rows)
                break
            except ValueError as err:
                output_fn(f"Error: {err}")

        output_fn("")
        if selected == "all":
            output_fn(render_all(rows))
        else:
            output_fn(render_single(selected, rows))


def main(argv: Sequence[str] | None = None) -> int:
    """Main CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list:
        print(format_pattern_list())
        return 0

    if args.pattern is None and args.rows is None:
        return run_interactive()

    if args.pattern is None or args.rows is None:
        parser.error("Both --pattern and --rows are required in non-interactive mode.")

    try:
        rows = validate_rows(args.rows)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 2

    if args.pattern == "all":
        print(render_all(rows))
    else:
        print(render_single(args.pattern, rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
