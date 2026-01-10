#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install  # no third-party libraries required for this script

import csv
import random
import string
from pathlib import Path


class EmailProcessor:
    """
    Reads email addresses from a CSV file, anonymizes them by modifying
    the local part and domain, and randomly selects a winner from the anonymized list.
    """

    def __init__(self, csv_filename: str) -> None:
        """
        Initialize with the CSV filename.

        Args:
            csv_filename (str): CSV file containing emails; expected in 'path-to-file' directory.
        """
        self.csv_file_path: Path = Path("path-to-file") / csv_filename

    def _generate_random_suffix(self, length: int = 4) -> str:
        """
        Generate a random ASCII string of given length.

        Args:
            length (int): Length of the random string.

        Returns:
            str: Random string of ASCII letters.
        """
        return "".join(random.choice(string.ascii_letters) for _ in range(length))

    def read_and_anonymize_emails(self) -> dict[int, str]:
        """
        Read emails from CSV, anonymize them by replacing part of the local part
        with a random string and forcing domain to 'gmail.com'.

        The first row containing 'Email Address' is treated as header and skipped.

        Returns:
            dict[int, str]: Mapping from row index to anonymized email.
        """
        anonymized_emails: dict[int, str] = {}
        try:
            with self.csv_file_path.open("r", newline="", encoding="utf-8") as csvfile:
                reader = csv.reader(csvfile)
                header_skipped = False

                for i, row in enumerate(reader):
                    if not header_skipped and "Email Address" in row:
                        header_skipped = True
                        continue

                    if row and row[0]:
                        try:
                            local_part, _ = row[0].split("@", maxsplit=1)
                            fake_email = (
                                f"{local_part[:4]}{self._generate_random_suffix()}@gmail.com"
                            )
                            anonymized_emails[i] = fake_email
                        except ValueError:
                            print(f"Skipping malformed email in row {i}: {row[0]}")
        except FileNotFoundError:
            print(f"Error: File not found: {self.csv_file_path}")
        except Exception as exc:
            print(f"Error reading CSV: {exc}")

        return anonymized_emails

    def get_random_winner_email(self) -> str | None:
        """
        Select a random anonymized email from the list.

        Returns:
            str | None: The winner's anonymized email, or None if no emails processed.
        """
        emails = self.read_and_anonymize_emails()
        if not emails:
            print("No emails found or processed to select a winner.")
            return None

        winner_index = random.choice(list(emails.keys()))
        winner_email = emails[winner_index]
        print(f"And the winner is {winner_email} (Index: {winner_index})")
        return winner_email


if __name__ == "__main__":
    # Example usage:
    # Replace 'your-file.csv' with the actual CSV filename.
    processor = EmailProcessor(csv_filename="your-file.csv")
    processor.get_random_winner_email()
