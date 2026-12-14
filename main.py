"""Write a one-line late excuse to the output file."""

import os


def excuse_text() -> str:
    parts = [
        "Sorry I'm late — ",
        "my elevator stopped ",
        "at every floor like ",
        "it was campaigning ",
        "for office and ",
        "needed my vote.",
    ]
    return "".join(parts)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(excuse_text())


if __name__ == "__main__":
    main()
