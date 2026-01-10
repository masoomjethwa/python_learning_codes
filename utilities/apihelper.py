#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-6-2025-07-24

# No external libraries required beyond standard Python.

"""
A refactored helper for introspection, inspired by "Dive Into Python".

This module provides a function to inspect objects (modules, classes,
functions, etc.) and print their callable methods along with their
docstrings. It serves as an educational example of introspection.

Note: In modern Python (2.1+), the built-in `pydoc` module (and its `help()`
function) offers more comprehensive and robust introspection capabilities.
This script is primarily for educational purposes or specific custom
introspection needs.
"""

from typing import Any, Callable, List, TypeVar, Optional

# Define a TypeVar for more precise type hinting of the 'obj' parameter
T = TypeVar('T')

def inspect_callable_members(obj: T, spacing: int = 10, collapse_docstrings: bool = True) -> None:
    """
    Prints a formatted list of callable members (methods/functions) of an object
    along with their (potentially collapsed) docstrings.

    Args:
        obj: The object to inspect (e.g., module, class, instance, list, dict, string).
        spacing: The minimum width for the method name column, padded with spaces.
                 This helps align the docstrings.
        collapse_docstrings: If True, multi-line docstrings will have their
                             whitespace collapsed into single spaces. If False,
                             docstrings will retain their original formatting.
    """
    callable_members: List[str] = [
        attr_name for attr_name in dir(obj)
        if callable(getattr(obj, attr_name, None))
    ]

    def process_docstring(s: Optional[str]) -> str:
        if s is None:
            return "(No docstring available)"
        if collapse_docstrings:
            return " ".join(s.split()).strip()
        return s.strip()

    output_lines: List[str] = []
    for member_name in sorted(callable_members):
        member_obj = getattr(obj, member_name)
        doc = getattr(member_obj, '__doc__', None)
        output_lines.append(f"{member_name.ljust(spacing)} {process_docstring(doc)}")

    print("\n".join(output_lines))


if __name__ == "__main__":
    print("--- Callable Members of 'str' (String Class) ---")
    inspect_callable_members(str, spacing=20)

    print("\n--- Callable Members of 'list' (List Class) with uncollapsed docstrings ---")
    inspect_callable_members(list, spacing=20, collapse_docstrings=False)

    print("\n--- Callable Members of 'inspect_callable_members' function ---")
    inspect_callable_members(inspect_callable_members, spacing=30)

    print("\n--- Callable Members of 'math' module (example, requires import) ---")
    import math
    inspect_callable_members(math, spacing=20)

    print("\n--- Docstring of Python's built-in help() function ---")
    try:
        from pydoc import help as pydoc_help
        print(pydoc_help.__doc__ if pydoc_help.__doc__ else "No docstring for pydoc.help")
    except ImportError:
        print("Could not import pydoc.help. This is unusual in standard Python 3 environments.")
