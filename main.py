#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (program/v1).

Writes a single line, the complaint of a houseplant nobody has
watered, to /output/entry.txt. Deterministic, no network,
standard library only.

Finalist (turnamen + M4c, 2026-12-03): varian eskalasi dari F3,
pemenang turnamen atas F4 (7-2 atas 9 call sah), yang mengalahkan
F3 6-0 atas call sah dan bertahan atas S2 (konfirmasi 2-0).
"""

import os

# Gate tersegel bounty: /output/entry.txt harus 1-140 karakter (code point).
# Penjaga ini memastikan program tidak pernah menulis teks di luar batas,
# apa pun yang terjadi pada konstanta TEXT di atas.
MAX_CHARS = 140

# Teks finalis V1 (136 code point, di dalam gate 1-140).
# Suara: tanaman itu sendiri; janji "besok" yang tak ditepati berubah
# menjadi tuduhan terbuka, lalu regu pencari dari akar-akarnya sendiri.
TEXT = "You keep saying 'I'll water it tomorrow'. Tomorrow has filed a missing-person report — on you — and the search party starts at my roots."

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
