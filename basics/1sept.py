#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]

from pathlib import Path


def get_file_paths() -> list[Path]:
    """
    Prompt the user to enter file names until 'Done' is entered.

    Returns:
        list[Path]: List of valid file paths entered by the user.
    """
    file_paths: list[Path] = []
    count = 1

    while True:
        file_name = input(f"File Name {count} (enter 'Done' to finish): ").strip()

        if file_name.lower() == "done":
            break

        file_paths.append(Path(file_name))
        count += 1

    return file_paths


def split_file_by_lines(file_path: Path, lines_per_file: int) -> None:
    """
    Split the given file into multiple parts, each with a specified number of lines.
    Each part includes the original file's header as the first line.

    Args:
        file_path (Path): Path to the input file.
        lines_per_file (int): Number of lines (excluding header) per output file.
    """
    if not file_path.exists():
        print(f"❌ File not found: {file_path}")
        return

    with file_path.open("r", encoding="utf-8") as infile:
        header = infile.readline()
        if not header:
            print(f"⚠️ File is empty: {file_path}")
            return

        part_number = 1
        line_buffer: list[str] = []

        for i, line in enumerate(infile, start=1):
            line_buffer.append(line)

            if i % lines_per_file == 0:
                output_path = file_path.with_stem(f"{file_path.stem}-Part{part_number}")
                with output_path.open("w", encoding="utf-8") as outfile:
                    outfile.write(header)
                    outfile.writelines(line_buffer)

                line_buffer.clear()
                part_number += 1

        # Write remaining lines if any
        if line_buffer:
            output_path = file_path.with_stem(f"{file_path.stem}-Part{part_number}")
            with output_path.open("w", encoding="utf-8") as outfile:
                outfile.write(header)
                outfile.writelines(line_buffer)


def main() -> None:
    """
    Main routine to gather input files and lines-per-file,
    then split each file accordingly.
    """
    input_files = get_file_paths()
    if not input_files:
        print("⚠️ No input files provided.")
        return

    while True:
        user_input = input("Lines Per File: ").strip()
        if user_input.isdigit() and int(user_input) > 0:
            lines_per_file = int(user_input)
            break
        print("❗ Please enter a valid positive integer.")

    for file in input_files:
        print(f"🔧 Processing '{file}'...")
        split_file_by_lines(file, lines_per_file)
        print(f"✅ Finished processing '{file}'.")


if __name__ == "__main__":
    main()
