"""One Line: The Worst Advice You Ever Actually Followed."""

import os

ENTRY = (
    "'Floss hard right before the dentist, they'll never know,' Dad said. "
    "My gums bled like a crime scene; she asked if I was safe at home."
)


def main() -> None:
    # The gate reads /output/entry.txt as UTF-8, 1-140 characters, one line.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
