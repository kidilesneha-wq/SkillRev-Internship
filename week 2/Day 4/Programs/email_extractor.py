
# Email Extractor using Regular Expressions

import re
from pathlib import Path

FILE_PATH = Path(__file__).parent.parent / "Files" / "emails.txt"

try:
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        text = file.read()

    emails = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    print("Extracted Email Addresses:")

    for email in emails:
        print(email)

    if not emails:
        print("No email addresses found.")

except FileNotFoundError:
    print("Email file not found.")

