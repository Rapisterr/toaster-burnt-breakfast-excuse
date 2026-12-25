"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You set me to bagel mode for sliced white bread again, "
    "so I gave it the full cobblestone treatment."
)


def main() -> None:
    # Gate: one UTF-8 line, 1-160 characters, no surrounding quotes.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
