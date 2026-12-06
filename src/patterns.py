"""Loop-driven number pattern generators with width-aware alignment."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

MIN_ROWS = 1
MAX_ROWS = 25


@dataclass(frozen=True)
class PatternSpec:
    """Metadata and generator function for a supported number pattern."""

    key: str
    name: str
    description: str
    generator: Callable[[int], str]


def validate_rows(rows: int | str, min_rows: int = MIN_ROWS, max_rows: int = MAX_ROWS) -> int:
    """Validate and normalize the requested row count N.

    Args:
        rows: Raw integer or numeric string representing the row count.
        min_rows: Minimum allowed number of rows (inclusive).
        max_rows: Maximum allowed number of rows (inclusive).

    Returns:
        Validated integer row count.

    Raises:
        ValueError: If rows is not a valid integer within [min_rows, max_rows].
    """
    if isinstance(rows, bool):
        raise ValueError("Row count must be an integer, not a boolean.")

    if isinstance(rows, str):
        stripped = rows.strip()
        if not stripped:
            raise ValueError("Row count cannot be empty.")
        try:
            parsed = int(stripped)
        except ValueError as exc:
            raise ValueError(f"Invalid row count '{rows}'. Please enter a whole number.") from exc
    elif isinstance(rows, int):
        parsed = rows
    else:
        raise ValueError("Row count must be an integer.")

    if parsed < min_rows or parsed > max_rows:
        raise ValueError(f"Row count must be between {min_rows} and {max_rows} (got {parsed}).")

    return parsed


def _build_palindromic_row(row: int, total_rows: int, cell_width: int) -> str:
    """Build a single centered palindromic row using nested loops for spacing and numbers."""
    parts: list[str] = []
    indent_unit = cell_width + 1

    # Nested loop 1: leading indentation spaces to center the row
    leading_units = total_rows - row
    for _ in range(leading_units):
        for _ in range(indent_unit):
            parts.append(" ")

    # Nested loop 2: ascending numbers from 1 to row
    for num in range(1, row + 1):
        parts.append(f"{num:>{cell_width}}")
        if num < row or row > 1:
            parts.append(" ")

    # Nested loop 3: descending numbers from row - 1 down to 1
    for num in range(row - 1, 0, -1):
        parts.append(f"{num:>{cell_width}}")
        if num > 1:
            parts.append(" ")

    return "".join(parts)


def centered_number_pyramid(rows: int) -> str:
    """Generate a centered palindromic number pyramid of height N."""
    n = validate_rows(rows)
    cell_width = len(str(n))
    lines: list[str] = []

    for row in range(1, n + 1):
        lines.append(_build_palindromic_row(row, n, cell_width))

    return "\n".join(lines)


def floyds_triangle(rows: int) -> str:
    """Generate Floyd's triangle with N rows and right-aligned columns."""
    n = validate_rows(rows)
    max_value = n * (n + 1) // 2
    cell_width = len(str(max_value))
    lines: list[str] = []
    current = 1

    for row in range(1, n + 1):
        row_parts: list[str] = []
        for col in range(1, row + 1):
            row_parts.append(f"{current:>{cell_width}}")
            if col < row:
                row_parts.append(" ")
            current += 1
        lines.append("".join(row_parts))

    return "\n".join(lines)


def inverted_number_triangle(rows: int) -> str:
    """Generate an inverted number triangle starting with N numbers on the first row."""
    n = validate_rows(rows)
    cell_width = len(str(n))
    lines: list[str] = []

    for row in range(n, 0, -1):
        row_parts: list[str] = []
        for col in range(1, row + 1):
            row_parts.append(f"{col:>{cell_width}}")
            if col < row:
                row_parts.append(" ")
        lines.append("".join(row_parts))

    return "\n".join(lines)


def number_diamond(rows: int) -> str:
    """Generate a symmetric palindromic number diamond with peak width at row N."""
    n = validate_rows(rows)
    cell_width = len(str(n))
    lines: list[str] = []

    # Upper half including middle row
    for row in range(1, n + 1):
        lines.append(_build_palindromic_row(row, n, cell_width))

    # Lower half mirroring rows N - 1 down to 1
    for row in range(n - 1, 0, -1):
        lines.append(_build_palindromic_row(row, n, cell_width))

    return "\n".join(lines)


PATTERNS: dict[str, PatternSpec] = {
    "pyramid": PatternSpec(
        key="pyramid",
        name="Centered Number Pyramid",
        description="Symmetric palindromic pyramid rising from 1 to row index and back.",
        generator=centered_number_pyramid,
    ),
    "floyd": PatternSpec(
        key="floyd",
        name="Floyd's Triangle",
        description="Sequential natural numbers arranged in right-aligned triangular rows.",
        generator=floyds_triangle,
    ),
    "inverted": PatternSpec(
        key="inverted",
        name="Inverted Number Triangle",
        description="Descending row lengths counting from 1 up to the remaining row width.",
        generator=inverted_number_triangle,
    ),
    "diamond": PatternSpec(
        key="diamond",
        name="Number Diamond",
        description="Mirrored palindromic pyramid forming a centered diamond of 2N - 1 rows.",
        generator=number_diamond,
    ),
}


def generate_pattern(pattern_key: str, rows: int | str) -> str:
    """Validate inputs and render the requested pattern by key."""
    key = pattern_key.strip().lower()
    if key not in PATTERNS:
        available = ", ".join(PATTERNS.keys())
        raise ValueError(f"Unknown pattern '{pattern_key}'. Choose from: {available}.")

    validated_rows = validate_rows(rows)
    return PATTERNS[key].generator(validated_rows)
