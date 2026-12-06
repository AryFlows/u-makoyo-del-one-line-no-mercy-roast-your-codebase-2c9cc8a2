import os

ENTRY = "Our scariest code is a cron job nobody owns: it runs at 3am, touches billing, and its only documentation is a commit message saying 'do not disable again'."


def validate_entry(text):
    """Check the entry stays one line within the 1-180 character limit."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    """Write the one-line roast to entry.txt in the output directory."""
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
