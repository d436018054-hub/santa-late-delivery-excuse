#!/usr/bin/env python3
"""Santa excuse entry: writes the one-liner to /output/entry.txt."""
import os
LINE = ("Sorry I'm late. Mrs. Claus hid my spare sleigh key, and the only elf " "who knew where was asleep in the wrapping closet. Phone on silent.")
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
