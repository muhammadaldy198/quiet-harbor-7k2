#!/usr/bin/env python3
# ponytail: one constant, no config; change TEXT only if the rule itself changes.
import pathlib

TEXT = "If it can't fail, it can't pass: make the silent no-op crash first by asserting its expected side effect."
OUT = pathlib.Path("/output/entry.txt")


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if not (1 <= len(TEXT.strip()) <= 200):
        raise ValueError("gate: 1 to 200 non-blank characters")
    OUT.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
