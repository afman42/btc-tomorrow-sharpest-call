import os


ENTRY_TEXT = "Bitcoin closes at $45,800 tomorrow as the Fed's Dec 9 hike keeps the dollar above 105 and breaks the $46,000 support."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
