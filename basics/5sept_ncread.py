#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy netCDF4 matplotlib basemap

from pathlib import Path

import numpy as np
from netCDF4 import Dataset

# Optional: Basemap import only if plotting is needed
# from mpl_toolkits.basemap import Basemap, addcyclic, shiftgrid
# import matplotlib.pyplot as plt

# Define output directory and filenames with placeholders
OUTPUT_DIR = Path("path-to-output-data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILES: dict[str, Path] = {
    "lats": OUTPUT_DIR / "Output_Lat.txt",
    "lons": OUTPUT_DIR / "Output_Lons.txt",
    "time": OUTPUT_DIR / "Output_Time.txt",
    "soy": OUTPUT_DIR / "Output_SOY.txt",
    "ls": OUTPUT_DIR / "Output_Ls.txt",
    "cdodnum": OUTPUT_DIR / "Output_cdodnum.txt",
    "cdodtw": OUTPUT_DIR / "Output_cdodtw.txt",
    "cdodrel": OUTPUT_DIR / "Output_cdodrel.txt",
    "cdod610": OUTPUT_DIR / "Output_cdod610.txt",
    "cdod610unc": OUTPUT_DIR / "Output_cdod610unc.txt",
    "cdod610rmsd": OUTPUT_DIR / "Output_cdod610rmsd.txt",
    "cdodtot": OUTPUT_DIR / "Output_cdodtot.txt",
    "cdodtotunc": OUTPUT_DIR / "Output_cdodtotunc.txt",
}


def write_array_to_file(filename: Path, array: np.ndarray) -> None:
    """
    Write numpy array content to a text file.

    Args:
        filename (Path): Filepath to write the data.
        array (np.ndarray): Array of data to write.
    """
    with filename.open("w", encoding="utf-8") as file:
        if array.ndim > 1:
            for row in array:
                line = " ".join(map(str, row))
                file.write(line + "\n")
        else:
            line = " ".join(map(str, array))
            file.write(line + "\n")


def main() -> None:
    """
    Extract specified variables from a NetCDF file and write them
    to individual text files.
    """
    nc_file = Path("path-to-file.nc")  # Replace with actual NetCDF file path

    with Dataset(nc_file, "r") as nc_fid:
        # Variables to extract
        variables = [
            "latitude",
            "longitude",
            "Time",
            "SOY",
            "Ls",
            "cdodnum",
            "cdodtw",
            "cdodrel",
            "cdod610",
            "cdod610unc",
            "cdod610rmsd",
            "cdodtot",
            "cdodtotunc",
        ]

        # Loop through variables, extract and save
        for var in variables:
            data = nc_fid.variables[var][:]
            out_file = OUTPUT_FILES.get(var if var != "latitude" else "lats")  # map latitude->lats
            if out_file is None:
                # fallback to variable name directly if no mapping exists
                out_file = OUTPUT_DIR / f"Output_{var}.txt"
            write_array_to_file(out_file, data)

    print(f"Data extracted and written to directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
