"""One line of earned pride: a fisherman lets his grandson take the lead."""

import os

ENTRY = (
    "After three winters mending torn nets by lantern light, old Pak Darma "
    "watched his grandson haul in his first full catch alone — and said "
    "nothing, just untied his own boat and let the boy row home first."
)


def main() -> None:
    # The brief requires a single line of 1-240 characters.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "  " not in ENTRY, "entry has double spaces"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
