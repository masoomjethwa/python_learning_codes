#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Database Connection String Builder
========================================

This script provides a utility function to construct a database
connection string from a dictionary of parameters. This is a common
pattern in applications that connect to various databases, allowing
for flexible configuration.

No external dependencies are required beyond the standard Python library.
"""

# --- Standard Library Imports ---
import sys
from typing import Dict # Using Dict for concrete type hinting as per Python 3.9+ preference


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


def build_connection_string(params: Dict[str, str]) -> str:
    """
    Builds a database connection string from a dictionary of key-value parameters.

    The connection string is formatted as "key1=value1;key2=value2;...".
    This format is commonly used by various database drivers (e.g., ODBC, SQL Server).

    Args:
        params (dict[str, str]): A dictionary where keys represent connection
                                 parameters (e.g., "server", "database", "uid")
                                 and values are their corresponding string values.

    Returns:
        str: A semi-colon separated string representing the database connection.
             Returns an empty string if the input dictionary is empty.

    Example:
        >>> build_connection_string({"server": "localhost", "database": "mydb"})
        'server=localhost;database=mydb'
    """
    # Use a generator expression with `";".join()` to efficiently create the string.
    # An f-string `f"{key}={value}"` formats each key-value pair.
    return ";".join(f"{key}={value}" for key, value in params.items())


def main() -> None:
    """
    Main function to demonstrate the usage of `build_connection_string`.

    It defines a sample set of connection parameters and prints the
    resulting connection string to the console.
    """
    # Define a dictionary of sample connection parameters.
    # In a real application, these might come from a configuration file
    # or environment variables.
    connection_params: Dict[str, str] = {
        "server": "mpilgrim",
        "database": "master",
        "uid": "sa",
        "pwd": "secret"  # In production, avoid hardcoding sensitive information like passwords.
    }

    print("Building connection string from parameters:")
    for key, value in connection_params.items():
        print(f"  {key}: {value}")

    # Call the function to build the connection string.
    connection_string: str = build_connection_string(connection_params)

    print("\nGenerated connection string:")
    print(connection_string)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `dict[str, str]`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    main()