import os

ENTRY = "My coffee maker starts at 7:10; I'm not entering my own kitchen before the staff."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
