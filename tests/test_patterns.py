"""Unit tests for number pattern generation, validation, and CLI behavior."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from src.cli import main, run_interactive
from src.patterns import (
    MAX_ROWS,
    MIN_ROWS,
    centered_number_pyramid,
    floyds_triangle,
    generate_pattern,
    inverted_number_triangle,
    number_diamond,
    validate_rows,
)


class TestValidateRows(unittest.TestCase):
    def test_valid_integers_and_strings(self) -> None:
        self.assertEqual(validate_rows(MIN_ROWS), MIN_ROWS)
        self.assertEqual(validate_rows(MAX_ROWS), MAX_ROWS)
        self.assertEqual(validate_rows("5"), 5)
        self.assertEqual(validate_rows("  12  "), 12)

    def test_invalid_values_raise_value_error(self) -> None:
        invalid_inputs = [
            0,
            -3,
            MAX_ROWS + 1,
            "",
            "   ",
            "abc",
            "3.5",
            3.5,
            True,
            False,
            None,
        ]
        for value in invalid_inputs:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_rows(value)  # type: ignore[arg-type]


class TestPatternGenerators(unittest.TestCase):
    def test_centered_number_pyramid_n1(self) -> None:
        self.assertEqual(centered_number_pyramid(1), "1")

    def test_centered_number_pyramid_n5(self) -> None:
        expected = "\n".join(
            [
                "        1",
                "      1 2 1",
                "    1 2 3 2 1",
                "  1 2 3 4 3 2 1",
                "1 2 3 4 5 4 3 2 1",
            ]
        )
        self.assertEqual(centered_number_pyramid(5), expected)

    def test_centered_number_pyramid_multidigit_alignment(self) -> None:
        lines = centered_number_pyramid(10).splitlines()
        self.assertEqual(len(lines), 10)
        # No trailing spaces on any line
        for line in lines:
            self.assertEqual(line, line.rstrip())
        # Peak value '10' is centered on the last line and aligns with ' 1' on row 1
        top_peak_index = lines[0].index("1")
        bottom_peak_index = lines[-1].index("10") + 1
        self.assertEqual(top_peak_index, bottom_peak_index)

    def test_floyds_triangle_n1(self) -> None:
        self.assertEqual(floyds_triangle(1), "1")

    def test_floyds_triangle_n5(self) -> None:
        expected = "\n".join(
            [
                " 1",
                " 2  3",
                " 4  5  6",
                " 7  8  9 10",
                "11 12 13 14 15",
            ]
        )
        self.assertEqual(floyds_triangle(5), expected)

    def test_inverted_number_triangle_n1(self) -> None:
        self.assertEqual(inverted_number_triangle(1), "1")

    def test_inverted_number_triangle_n5(self) -> None:
        expected = "\n".join(
            [
                "1 2 3 4 5",
                "1 2 3 4",
                "1 2 3",
                "1 2",
                "1",
            ]
        )
        self.assertEqual(inverted_number_triangle(5), expected)

    def test_inverted_number_triangle_multidigit(self) -> None:
        lines = inverted_number_triangle(10).splitlines()
        self.assertEqual(len(lines), 10)
        self.assertEqual(lines[0], " 1  2  3  4  5  6  7  8  9 10")
        self.assertEqual(lines[-1], " 1")

    def test_number_diamond_n1(self) -> None:
        self.assertEqual(number_diamond(1), "1")

    def test_number_diamond_n4(self) -> None:
        expected = "\n".join(
            [
                "      1",
                "    1 2 1",
                "  1 2 3 2 1",
                "1 2 3 4 3 2 1",
                "  1 2 3 2 1",
                "    1 2 1",
                "      1",
            ]
        )
        self.assertEqual(number_diamond(4), expected)

    def test_generate_pattern_dispatch_and_errors(self) -> None:
        self.assertEqual(generate_pattern("  FLOYD ", "3"), "1\n2 3\n4 5 6")
        with self.assertRaises(ValueError):
            generate_pattern("unknown", 5)


class TestCLI(unittest.TestCase):
    def test_cli_list_flag(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            exit_code = main(["--list"])
        self.assertEqual(exit_code, 0)
        output = stdout.getvalue()
        self.assertIn("pyramid", output)
        self.assertIn("floyd", output)
        self.assertIn("inverted", output)
        self.assertIn("diamond", output)

    def test_cli_single_pattern(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            exit_code = main(["--pattern", "pyramid", "--rows", "3"])
        self.assertEqual(exit_code, 0)
        output = stdout.getvalue()
        self.assertIn("=== Centered Number Pyramid (N = 3) ===", output)
        self.assertIn("    1\n  1 2 1\n1 2 3 2 1", output)

    def test_cli_all_patterns(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            exit_code = main(["--pattern", "all", "--rows", "3"])
        self.assertEqual(exit_code, 0)
        output = stdout.getvalue()
        self.assertIn("Centered Number Pyramid", output)
        self.assertIn("Floyd's Triangle", output)
        self.assertIn("Inverted Number Triangle", output)
        self.assertIn("Number Diamond", output)

    def test_cli_invalid_rows_returns_nonzero(self) -> None:
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            exit_code = main(["--pattern", "floyd", "--rows", "-2"])
        self.assertEqual(exit_code, 2)
        self.assertIn("Error:", stderr.getvalue())

    def test_interactive_flow_handles_invalid_inputs_and_quits(self) -> None:
        scripted_inputs = iter(["invalid", "2", "0", "abc", "4", "q"])
        outputs: list[str] = []

        exit_code = run_interactive(
            input_fn=lambda _prompt: next(scripted_inputs),
            output_fn=outputs.append,
        )
        self.assertEqual(exit_code, 0)
        combined = "\n".join(outputs)
        self.assertIn("Invalid selection.", combined)
        self.assertIn("Error: Row count must be between", combined)
        self.assertIn("Error: Invalid row count", combined)
        self.assertIn("=== Floyd's Triangle (N = 4) ===", combined)
        self.assertIn("Goodbye!", combined)


if __name__ == "__main__":
    unittest.main()
