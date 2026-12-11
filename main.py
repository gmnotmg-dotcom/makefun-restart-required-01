import os

ENTRY = (
    "Restart required. Your unsaved spreadsheet, 47 tabs, and half-typed "
    "email are now hostages, and the deadline is in 9 minutes. Snooze is "
    "decorative. We will reopen everything. We won't."
)


def main():
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry must be 1-199 non-whitespace chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
