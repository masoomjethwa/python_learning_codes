#!/usr/bin/env python3

"""
========================================
NetCDF Metadata Inspector
========================================

This script provides a refactored utility to inspect and display metadata
from a NetCDF file. It leverages the `netCDF4` library to extract global
attributes, dimensions, and variables, presenting them in a structured format
using Python's `logging` module for better output management.

This functionality is akin to the `ncdump` command-line tool, offering
a programmatic way to understand the structure and content of NetCDF datasets.

Required libraries:
# pip install netCDF4
"""

# --- Standard Library Imports ---
import logging
import sys
from pathlib import Path
from typing import Any

# --- Third-Party Imports ---
from netCDF4 import Dataset, Variable # Specifically import Variable for type hinting


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# Configure logging for better feedback and clear output levels.
# This sets up a basic console logger that displays INFO messages and above.
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')


def ncdump_refactored(netcdf_dataset: Dataset) -> tuple[dict[str, Any], dict[str, int], dict[str, Variable]]:
    """
    Extracts and organizes NetCDF global attributes, dimensions, and variables
    from an open `netCDF4.Dataset` object.

    This function provides a programmatic way to get a structured overview
    of a NetCDF file's metadata.

    Args:
        netcdf_dataset (Dataset): An open `netCDF4.Dataset` object in read mode.

    Returns:
        tuple[dict[str, Any], dict[str, int], dict[str, Variable]]:
            A tuple containing three dictionaries:
            - nc_attrs (dict[str, Any]): A dictionary where keys are global
              attribute names and values are their corresponding data.
            - nc_dims (dict[str, int]): A dictionary where keys are dimension
              names and values are their sizes (integer). For unlimited
              dimensions, this will be the current size.
            - nc_vars (dict[str, Variable]): A dictionary where keys are variable
              names and values are their `netCDF4.Variable` objects. This allows
              further inspection of variable-specific attributes, shape, and dtype.
    """
    # Extract global attributes using a dictionary comprehension.
    # `netcdf_dataset.ncattrs()` returns a list of attribute names.
    # `getattr(netcdf_dataset, attr_name)` retrieves the value of each attribute.
    nc_attrs: dict[str, Any] = {
        attr_name: getattr(netcdf_dataset, attr_name)
        for attr_name in netcdf_dataset.ncattrs()
    }

    # Extract dimensions and their sizes.
    # `netcdf_dataset.dimensions` is a dictionary-like object.
    # `.size` property of each dimension object gives its length.
    nc_dims: dict[str, int] = {
        dim_name: netcdf_dataset.dimensions[dim_name].size
        for dim_name in netcdf_dataset.dimensions
    }

    # Extract variables.
    # `netcdf_dataset.variables` is a dictionary-like object where values are
    # `netCDF4.Variable` objects.
    nc_vars: dict[str, Variable] = {
        var_name: netcdf_dataset.variables[var_name]
        for var_name in netcdf_dataset.variables
    }

    return nc_attrs, nc_dims, nc_vars


def main() -> None:
    """
    Main function to open a NetCDF file, extract its metadata using the refactored
    `ncdump_refactored` function, and print a summary to the console using logging.
    """
    # --- Configuration ---
    # Define the path to the NetCDF file to be inspected.
    # IMPORTANT: Replace 'path-to-file/your_netcdf_file.nc' with the actual
    # absolute or relative path to your NetCDF file.
    netcdf_file_path: Path = Path('path-to-file/your_netcdf_file.nc')

    # --- File Path Validation ---
    # Check if the specified path points to an existing file.
    if not netcdf_file_path.exists():
        logging.error(f"Error: The file '{netcdf_file_path}' does not exist.")
        sys.exit(1) # Exit with an error code
    # Check if the path actually points to a file (not a directory).
    if not netcdf_file_path.is_file():
        logging.error(f"Error: '{netcdf_file_path}' is not a file.")
        sys.exit(1) # Exit with an error code

    # --- NetCDF File Processing ---
    try:
        # Open the NetCDF file in read mode using a `with` statement.
        # This ensures the file is properly closed even if errors occur.
        with Dataset(netcdf_file_path, 'r') as nc_fid:
            logging.info(f"Successfully opened NetCDF file: {netcdf_file_path}")

            # Use the refactored ncdump function to get metadata.
            nc_attrs, nc_dims, nc_vars = ncdump_refactored(nc_fid)

            # --- Print Global Attributes ---
            logging.info("\n--- NetCDF Global Attributes ---")
            if nc_attrs:
                for attr, value in nc_attrs.items():
                    logging.info(f"  {attr}: {value}")
            else:
                logging.info("  No global attributes found.")

            # --- Print Dimensions ---
            logging.info("\n--- NetCDF Dimensions ---")
            if nc_dims:
                for dim, size in nc_dims.items():
                    logging.info(f"  {dim}: {size} (unlimited)" if nc_fid.dimensions[dim].isunlimited() else f"  {dim}: {size}")
            else:
                logging.info("  No dimensions found.")

            # --- Print Variables ---
            logging.info("\n--- NetCDF Variables ---")
            if nc_vars:
                for var_name, var_obj in nc_vars.items():
                    # Display basic variable info: name, shape, data type.
                    logging.info(f"  {var_name}: Shape={var_obj.shape}, Dtype={var_obj.dtype}")
                    # Optionally, uncomment the following block to print all attributes for each variable.
                    # This provides more detailed information like units, long_name, etc.
                    # if var_obj.ncattrs():
                    #     for attr_name in var_obj.ncattrs():
                    #         logging.info(f"    {attr_name}: {getattr(var_obj, attr_name)}")
                    # else:
                    #     logging.info("    (No variable attributes)")
            else:
                logging.info("  No variables found.")

        logging.info("\nNetCDF metadata inspection complete.")

    except FileNotFoundError:
        # This specific error is caught by initial path validation, but kept for robustness.
        logging.error(f"Error: The NetCDF file was not found at {netcdf_file_path}")
        sys.exit(1)
    except Exception as e:
        # Catch any other unexpected errors during NetCDF file processing.
        logging.error(f"An unexpected error occurred while reading the NetCDF file: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for features like built-in generic types (`dict[str, Any]`, `tuple`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    main()