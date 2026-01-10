#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24
# pip install unittest (built-in)

"""
Unit tests for apihelper.py module.

Adapted to Python 3 from original "Dive Into Python" example.

Tests:
- Known output of info() function
- Spacing and collapse arguments
- Error handling on bad input
"""

import sys
import unittest
from io import StringIO
import apihelper  # Assumes apihelper.py is in the same directory or PYTHONPATH


class Redirector(unittest.TestCase):
    """Helper class to redirect stdout to capture print output."""

    def setUp(self) -> None:
        self._original_stdout = sys.stdout
        self._redirected_output = StringIO()
        sys.stdout = self._redirected_output

    def tearDown(self) -> None:
        sys.stdout = self._original_stdout

    def get_output(self) -> str:
        """Get captured stdout content."""
        self._redirected_output.seek(0)
        return self._redirected_output.read()


class KnownValues(Redirector):
    def test_info_output(self) -> None:
        """info() should print expected output for apihelper module."""
        apihelper.info(apihelper)
        output = self.get_output()
        expected = (
            "info       Print methods and doc strings. Takes module, class, list, dictionary, or string.\n"
        )
        self.assertEqual(output, expected)


class ParamChecks(Redirector):
    def test_spacing_argument(self) -> None:
        """info() should respect the spacing argument for formatting."""
        apihelper.info(apihelper, spacing=20)
        output = self.get_output()
        expected = (
            "info                 Print methods and doc strings. Takes module, class, list, dictionary, or string.\n"
        )
        self.assertEqual(output, expected)

    def test_collapse_argument(self) -> None:
        """info() should respect the collapse argument to preserve whitespace."""
        apihelper.info(apihelper, collapse=False)
        output = self.get_output()
        expected = (
            "info       Print methods and doc strings.\n\n\tTakes module, class, list, dictionary, or string.\n"
        )
        self.assertEqual(output, expected)


class BadInput(unittest.TestCase):
    def test_no_object_argument(self) -> None:
        """info() should raise TypeError when required 'obj' argument is missing."""
        with self.assertRaises(TypeError):
            apihelper.info(spacing=20)  # missing 'obj' positional argument


if __name__ == "__main__":
    unittest.main()
