#!/usr/bin/env python3
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.txt")


def run_main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    r = subprocess.run([sys.executable, str(REPO / "main.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return OUT.read_bytes()


def test_gate_char_sentence_utf8_one_line():
    raw = run_main()
    text = raw.decode("utf-8")
    assert 1 <= len(text.strip()) <= 200, len(text.strip())
    assert text.strip()
    assert "\n" not in text.strip()
    assert text.count(".") + text.count("!") + text.count("?") == 1
    assert "\t" not in text


def test_deterministic_two_runs_identical():
    a = run_main()
    b = run_main()
    assert a == b


if __name__ == "__main__":
    test_gate_char_sentence_utf8_one_line()
    test_deterministic_two_runs_identical()
    print("test_entry: ALL PASS")
