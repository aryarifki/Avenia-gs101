#!/usr/bin/env python3
"""Merge fragment konfigurasi ke defconfig kernel — aman versi, gagal transparan.

Dipakai .github/workflows/build-kernel-mainline.yml (dan bisa dipakai jalur lain).

Kenapa bukan `scripts/config` + `sed`: pada tree yang bergerak cepat, simbol dari
dokumen upstream sering sudah berganti nama atau tidak ada. Tanpa cek indeks
Kconfig, Kconfig membuangnya diam-diam dan quality gate gagal tanpa sebab jelas.
Skrip ini:
  1. membangun indeks `config NAME` dari seluruh Kconfig* di tree,
  2. hanya menerapkan simbol yang ADA di indeks (sisanya ::warning:: + dilewati),
  3. menolak simbol terlarang bila diminta (--forbid),
  4. menulis daftar efektif (--resolved) untuk dipakai quality gate,
  5. menangani nilai string (mis. CONFIG_LOCALVERSION="-Avenia") maupun bool.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

LINE_RE = re.compile(r'^(CONFIG_[A-Z0-9_]+)=(.+)$')

def kconfig_index(tree: Path) -> set[str]:
    idx: set[str] = set()
    pat = re.compile(r'^(?:menu)?config ([A-Z0-9_]+)$')
    for p in tree.rglob("Kconfig*"):
        if not p.is_file():
            continue
        try:
            text = p.read_text(errors="ignore")
        except OSError:
            continue
        for line in text.splitlines():
            m = pat.match(line.strip())
            if m:
                idx.add(m.group(1))
    return idx

def apply_symbol(defconfig: Path, sym: str, value: str) -> bool:
    """Set sym=value; True bila baris defconfig benar-benar berubah."""
    lines = defconfig.read_text().splitlines()
    for i, line in enumerate(lines):
        if line.startswith(f"{sym}=") or line == f"# {sym} is not set":
            new = f"{sym}={value}"
            if line == new:
                return False
            lines[i] = new
            defconfig.write_text("\n".join(lines) + "\n")
            return True
    defconfig.write_text("\n".join(lines) + f"\n{sym}={value}\n")
    return True

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tree", required=True, type=Path)
    ap.add_argument("--defconfig", required=True, type=Path)
    ap.add_argument("--fragment", action="append", default=[], type=Path)
    ap.add_argument("--resolved", type=Path)
    ap.add_argument("--forbid", action="append", default=[])
    args = ap.parse_args()

    idx = kconfig_index(args.tree)
    print(f"[i] indeks Kconfig: {len(idx)} simbol", flush=True)

    resolved: list[str] = []
    added = skipped = 0
    for frag in args.fragment:
        if not frag.is_file():
            print(f"::error::fragment tidak ada: {frag}", file=sys.stderr)
            return 1
        for raw in frag.read_text().splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = LINE_RE.match(line)
            if not m:
                continue  # baris non-CONFIG (mis. komentar bebas) diabaikan
            sym, value = m.group(1), m.group(2)
            base = sym[len("CONFIG_"):]
            if sym in args.forbid:
                print(f"::error::{sym} masuk daftar terlarang untuk jalur ini", file=sys.stderr)
                return 1
            if base not in idx:
                print(f"::warning::{sym} tidak ada di Kconfig tree ini — dilewati")
                skipped += 1
                continue
            if apply_symbol(args.defconfig, sym, value):
                added += 1
            resolved.append(line)

    if resolved:
        print(f"[✓] {len(resolved)} simbol diterapkan ({added} baris defconfig berubah, "
              f"{skipped} dilewati)")

    if args.resolved:
        args.resolved.write_text("\n".join(resolved) + "\n")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as fh:
            fh.write("### Merge fragment konfigurasi\n")
            fh.write(f"- simbol efektif: {len(resolved)}\n")
            fh.write(f"- baris defconfig berubah: {added}\n")
            fh.write(f"- dilewati (tidak ada di Kconfig): {skipped}\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
