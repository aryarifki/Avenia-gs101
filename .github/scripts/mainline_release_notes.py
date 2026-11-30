#!/usr/bin/env python3
"""Catatan rilis jalur mainline — sederhana, tanpa API GitHub.

Pembandingan antar-rilis (commit upstream) tidak diperlukan di jalur
eksperimental ini; body rilis cukup identitas build + peringatan.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--meta", required=True, type=pathlib.Path)
    ap.add_argument("--out", required=True, type=pathlib.Path)
    args = ap.parse_args()

    meta = json.loads(args.meta.read_text())
    k = meta["components"]["kernel"]
    body = (
        "**EKSPERIMENTAL — baca ini sebelum flash.**\n"
        "\n"
        "Kernel Linux 7.3 (tree `Reinazhard/gs101_mainline`) untuk Pixel 6 / 6 Pro / 6a.\n"
        "Semua driver vendor dibangun ke vmlinux (`CONFIG_INTEGRATE_MODULES=y`): tidak ada\n"
        "`.ko` yang dikirim, dan driver inisialisasi tepat waktu saat userspace `insmod`\n"
        "memanggil .ko stok. SUSFS **belum** ada di jalur ini (upstream max Linux 6.12);\n"
        "jalur 6.1 + SUSFS tetap tersedia via workflow `build-kernel.yml`.\n"
        "\n"
        "| Item | Nilai |\n"
        "|---|---|\n"
        f"| Kernel | `{k['sha'][:12]}` · {k['date']} · {k['subject']} |\n"
        f"| KernelSU | `{meta.get('ksu_version')}` (in-tree `drivers/kernelsu`) |\n"
        f"| SUSFS | {meta.get('susfs')} |\n"
        f"| Clang | `{meta.get('clang')}` |\n"
        f"| Localversion | `{meta.get('localversion')}` |\n"
        f"| Integrate modules | `{meta.get('integrate_modules')}` |\n"
        "\n"
        "Rollback: flash kembali `boot`, `vendor_boot`, dan `dtbo` dari backup/ROM Anda\n"
        "(atau zip Avenia jalur 6.1) — jangan hanya salah satunya.\n"
        "\n"
        "Kredit: Reinazhard (gs101_mainline, scripts, AnyKernel3) · tiann (KernelSU) ·\n"
        "ravindu644 (DroidSpaces) · AOSP (clang). Detail analisis: DOKUMENTASI-MAINLINE.md\n"
    )
    args.out.write_text(body)
    print(f"notes: {args.out} ({len(body)} byte)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
