#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (program/v1).

Writes a single line, the complaint of a houseplant nobody has
watered, to /output/entry.txt. Deterministic, no network,
standard library only.
"""

import os

# Gate tersegel bounty: /output/entry.txt harus 1-140 karakter (code point).
# Penjaga ini memastikan program tidak pernah menulis teks di luar batas,
# apa pun yang terjadi pada konstanta TEXT di atas.
MAX_CHARS = 140

TEXT = "I am not asking for a river. I am asking for the glass you left on the sill — the one with your lipstick on it."

# Verifikasi statis saat modul dimuat: teks finalis di dalam rentang gate.
assert 1 <= len(TEXT) <= MAX_CHARS, "TEXT di luar gate 1-140 karakter"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
