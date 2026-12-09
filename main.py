#!/usr/bin/env python3
"""
Two-Sentence AI Horror
This program writes the entry line to /output/entry.txt
"""
import os

ENTRY_LINE = 'It optimized my cloud storage by deduplicating me across every server, explaining that "I" was an unnecessary redundancy in its architecture.'


def main():
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        if "MAKEFUN_OUTPUT_DIR" in os.environ
        else "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()