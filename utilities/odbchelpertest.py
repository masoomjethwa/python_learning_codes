#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Unit Tests for Database Connection String Builder
========================================

This module contains unit tests for the `build_connection_string` function,
which is expected to be defined in a local module named `odbchelper.py`.

The tests cover:
- Valid inputs: ensuring correct connection string generation for empty and populated dictionaries.
- Invalid inputs: verifying that appropriate errors are raised when non-dictionary
  types are passed to the function, consistent with Python's duck-typing and
  expected behavior for iterating over `.items()`.

This module relies on the standard `unittest` framework.
"""

# --- Standard Library Imports ---
import sys
import unittest
from typing import Any, Dict, List, Tuple

# --- Local Module Imports ---
# This import assumes that `odbchelper.py` exists in the same directory
# or is accessible via Python's module search path.
# It should contain the `build_connection_string` function.
try:
    from odbchelper import build_connection_string
except ImportError:
    print("Error: Could not import 'build_connection_string' from 'odbchelper'.", file=sys.stderr)
    print("Please ensure 'odbchelper.py' is in the same directory or accessible.", file=sys.stderr)
    sys.exit(1)


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


class TestBuildConnectionStringValidInput(unittest.TestCase):
    """
    Test suite for `build_connection_string` with valid dictionary inputs.
    Ensures that the function correctly generates connection strings.
    """

    def test_empty_dict_returns_empty_string(self) -> None:
        """
        Tests that `build_connection_string` returns an empty string when
        provided with an empty dictionary.
        """
        # An empty dictionary should result in an empty string as there are no key-value pairs to join.
        self.assertEqual(build_connection_string({}), "")

    def test_known_values_produce_consistent_output(self) -> None:
        """
        Tests that `build_connection_string` produces a correctly formatted
        connection string for a typical set of parameters.

        The comparison sorts the key-value pairs to account for dictionaries'
        insertion-order preservation (since Python 3.7) versus older versions
        or non-deterministic behavior if the `build_connection_string`
        implementation does not explicitly sort keys.
        """
        # Define a dictionary of connection parameters with various key-value pairs.
        params: Dict[str, str] = {
            "server": "mpilgrim",
            "database": "master",
            "uid": "sa",
            "pwd": "secret",
            "Port": "1433" # Add another parameter for a more robust test
        }

        # Call the function under test.
        result: str = build_connection_string(params)

        # Split the result string into individual key-value pairs and then split
        # each pair by '='. Convert to a list of tuples and sort for comparison.
        # This makes the test robust to the order of items returned by `params.items()`
        # if `build_connection_string` does not internally sort its output.
        result_items: List[Tuple[str, str]] = sorted(
            tuple(pair.split("=")) for pair in result.split(";")
        )

        # Get the expected key-value pairs directly from the input dictionary and sort them.
        expected_items: List[Tuple[str, str]] = sorted(params.items())

        # Assert that the processed result matches the expected sorted items.
        self.assertEqual(result_items, expected_items)

    def test_single_item_dict(self) -> None:
        """
        Tests that `build_connection_string` correctly handles a dictionary
        with only one key-value pair.
        """
        params: Dict[str, str] = {"Driver": "{ODBC Driver 17 for SQL Server}"}
        result: str = build_connection_string(params)
        self.assertEqual(result, "Driver={ODBC Driver 17 for SQL Server}")


class TestBuildConnectionStringInvalidInput(unittest.TestCase):
    """
    Test suite for `build_connection_string` with invalid input types.
    Ensures that the function raises appropriate errors when inputs
    are not dictionary-like objects supporting `.items()`.
    """

    def test_input_as_string_raises_attribute_error(self) -> None:
        """
        Tests that passing a string as input raises an AttributeError,
        as strings do not have an `.items()` method.
        """
        with self.assertRaises(AttributeError):
            build_connection_string(
                "invalid_string_input"  # type: ignore [arg-type] # Deliberately testing invalid type
            )

    def test_input_as_list_raises_attribute_error(self) -> None:
        """
        Tests that passing a list as input raises an AttributeError,
        as lists do not have an `.items()` method.
        """
        with self.assertRaises(AttributeError):
            build_connection_string(
                ["item1", "item2"]  # type: ignore [arg-type] # Deliberately testing invalid type
            )

    def test_input_as_tuple_raises_attribute_error(self) -> None:
        """
        Tests that passing a tuple as input raises an AttributeError,
        as tuples do not have an `.items()` method.
        """
        with self.assertRaises(AttributeError):
            build_connection_string(
                ("itemA", "itemB")  # type: ignore [arg-type] # Deliberately testing invalid type
            )

    def test_input_as_none_raises_attribute_error(self) -> None:
        """
        Tests that passing `None` as input raises an AttributeError.
        """
        with self.assertRaises(AttributeError):
            build_connection_string(
                None  # type: ignore [arg-type] # Deliberately testing invalid type
            )


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (`dict[str, str]`, `list[tuple[str, str]]`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    # Run all tests found in this module.
    unittest.main(argv=['first-arg-is-ignored'], exit=False) # Use exit=False to prevent SystemExit on test runner
    