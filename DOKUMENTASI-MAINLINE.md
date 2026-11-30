# DOKUMENTASI MAINLINE — Avenia gs101 (Linux 7.3, tree `Reinazhard/gs101_mainline`)

> Status: **EKSPERIMENTAL**. Dokumen ini adalah laporan analisis migrasi jalur
> kernel Avenia dari `Reinazhard/guacamole_sickness` (android14-6.1, 6.1.177,
> GKI + modul vendor stok) ke `Reinazhard/gs101_mainline` (branch
> `android18-7.3`, Linux 7.3.x, "android-mainline on stock OS").
> Analisis dilakukan 2026-11-30 pada HEAD upstream `1d5ed1e12a61` (2026-11-25).

---

## 1. Ringkasan hasil analisis (jujur, tanpa dibumbui)

| Aspek | Status | Bukti |
|---|---|---|
| Sumber tree baru | ✅ siap dipakai | `git clone` HEAD `1d5ed1e12a61`, Linux **7.3.0**, 1.495.050 commit (liniase Linus utuh sejak 2.6.12) |
| Defconfig Pixel 6 | ✅ ada & tervalidasi | `make ARCH=arm64 raviole_defconfig` → sukses (11.7 s), `.config` 6100+ simbol |
| KernelSU | ✅ terjaga, malah lebih baik | **in-tree** `drivers/kernelsu` (Kbuild `KSU_VERSION := 32680` — sama persis dengan build 6.1 Avenia r25). `CONFIG_KSU=y` default, tidak butuh clone fork lagi |
| DroidSpaces | ✅ terjaga + **bonus** | 20/20 simbol requirement terverifikasi `=y` di `.config` hasil merge; **plus** `CFS_BANDWIDTH`/`CGROUP_PIDS`/`MEMCG` kini AKTIF (di 6.1 dilarang) |
| SUSFS | ❌ **tidak bisa dipertahankan** di 7.3 | Detail di §3 — ini satu-satunya fitur yang hilang di jalur mainline |
| Modul vendor stok | ✅ bukan masalah (berbeda dari dugaan awal) | Tree memakai `CONFIG_INTEGRATE_MODULES=y` (patch Sultan/kerneltoast): semua driver `=m` dibangun ke vmlinux dan **di-init saat userspace `insmod`** — jadi `do.modules=0` AK3 tetap benar dan tidak ada `.ko` yang perlu dikirim |
| DTB/DTBO oriole | ✅ terverifikasi build | `make dtbs` sukses (33 s): `gs101-a0.dtb`, `gs101-b0.dtb`, 28 dtbo termasuk `gs101-oriole*.dtbo` |
| Build Image.lz4 | ⚠️ belum dijalankan di container ini | Butuh clang r614150 (~1 GB) + RAM > 3 GB; container ini 3,7 GB tanpa swap. Build dipindahkan ke GitHub Actions (runner 4-core/16 GB) |
| Kompilasi banner `9101` | ✅ patch diterapkan bersih | `patch -p1` sukses di tree HEAD |
| Localversion | ✅ `7.3.0-Avenia-ybrt` | `make kernelrelease` dengan fragment `CONFIG_LOCALVERSION="-Avenia"` + build.sh `-ybrt` |

## 2. Kenapa jalur ini dipisah dari jalur 6.1+SUSFS

Dua tree berbeda secara fundamental:

| | jalur 6.1 (`guacamole_sickness`) | jalur 7.3 (`gs101_mainline`) |
|---|---|---|
| Kernel | 6.1.177 (ACK android14-6.1) | 7.3.0 (mainline + gs101 device support) |
| Modul vendor | **prebuilt stok Pixel 6** (GKI kABI) → defconfig dikunci (`CFS_BANDWIDTH`/`CGROUP_PIDS` dilarang, patch 9001 memindah slot `sysvipc`) | **semua dibangun dari tree** (`INTEGRATE_MODULES`) → batasan kABI hangus |
| KernelSU | clone `Reinazhard/KernelSU@fork` ke `kernel/KernelSU` | in-tree `drivers/kernelsu` (v32680) |
| SUSFS | v2.3.0 integrated (fs/susfs.c) | tidak ada (lihat §3) |
| Patch Avenia | 9001–9005 | 9101 (banner) + fragment config; 9001/9003 tidak relevan |

Karena itu repo kini punya dua workflow:
- `.github/workflows/build-kernel.yml` — jalur 6.1 + SUSFS (TIDAK diubah; tetap rilis otomatis).
- `.github/workflows/build-kernel-mainline.yml` — jalur 7.3 (artifact saja; rilis hanya bila input `publish=1`).

## 3. SUSFS di 7.3 — hasil investigasi (kenapa hilang)

1. Upstream SUSFS (`gitlab.com/simonpunk/susfs4ksu`) hanya punya cabang sampai
   `gki-android16-6.12` (v2.4.0). Tidak ada 6.13/6.14/…/7.3.
2. Patch v2.4.0 @6.12 diuji langsung terhadap tree 7.3 → **15 file gagal apply**:
   `fs/namespace.c, fs/notify/fdinfo.c, fs/open.c, fs/proc/base.c, fs/proc/fd.c,
   fs/proc/task_mmu.c, fs/read_write.c, fs/readdir.c, fs/stat.c, fs/super.c,
   kernel/reboot.c, kernel/sys.c, mm/memory.c, security/selinux/hooks.c` (+ satu lagi).
   Patch itu sendiri 3496 baris / 27 file.
3. `drivers/kernelsu` in-tree tidak berisi satu pun integrasi `susfs`, jadi tidak
   ada jalan setengah-jadi.

Kesimpulan: mempertahankan SUSFS berarti forward-port ±3.500 baris ke API 7.3
dengan risiko security-relevant tinggi dan **tidak bisa diverifikasi** di sini
(tanpa perangkat uji + tanpa kapasitas build). Keputusan yang diambil: jalur
mainline **jujur menyatakan tanpa SUSFS** (meta rilis menulis `susfs: n/a`),
dan SUSFS tetap tersedia lewat jalur 6.1 yang tidak disentuh. Port manual bisa
dikerjakan belakangan bila upstream menerbitkan cabang 7.x.

## 4. Apa yang diterapkan di repo ini

| File | Perubahan |
|---|---|
| `.github/workflows/build-kernel-mainline.yml` (baru) | Build jalur 7.3: clone `gs101_mainline@android18-7.3` + `scripts@main` + `AnyKernel3@raviole`, patch `9101`, merge fragment + requirement DroidSpaces, guard AK3, build via `scripts/raviole/build.sh`, quality gate, smoke test, artifact; rilis manual via `publish=1` |
| `configs/avenia-mainline.fragment` (baru) | Identitas (`-Avenia`), namespace/IPC DroidSpaces, netfilter container, tmpfs xattr/ACL, dan `CFS_BANDWIDTH`/`CGROUP_PIDS`/`MEMCG` (aman di 7.3) |
| `patches-mainline/9101-avenia-ksu-banner.patch` (baru) | Banner dmesg `Avenia Kernel by aryarifki || welcome to KernelSU …` di `drivers/kernelsu/core/init.c` (setara 9005, path baru) |
| `.github/scripts/merge_config_fragment.py` (baru) | Merge fragment dengan validasi indeks Kconfig (pengganti shell ad-hoc; menangani nilai string & warning simbol hilang) |
| `.github/scripts/mainline_release_notes.py` (baru) | Catatan rilis jalur mainline (tanpa API, tanpa asumsi SUSFS) |
| `patches/9001…9005`, `build-kernel.yml` | **Tidak diubah** — jalur 6.1 + SUSFS tetap jalan |

## 5. Validasi yang benar-benar dijalankan (bukan klaim)

1. `git apply`/`patch` `9101` pada tree 7.3 HEAD → sukses (dry run + run).
2. `merge_config_fragment.py` → 42 simbol, 0 skip, 0 terlarang.
3. `make O=… ARCH=arm64 raviole_defconfig` + `olddefconfig` → semua simbol
   requirement `=y`, `CONFIG_KSU=y`, `CONFIG_INTEGRATE_MODULES=y`,
   `CONFIG_LOCALVERSION="-Avenia"`.
4. `make O=… ARCH=arm64 dtbs` → 2 dtb + 28 dtbo termasuk oriole.
5. `make kernelrelease` dengan `LOCALVERSION=-ybrt` → `7.3.0-Avenia-ybrt`.
6. YAML ketiga workflow lolos parse.

Yang **belum** diverifikasi (jujur): kompilasi penuh `Image.lz4` (coba di Actions),
boot di perangkat, dan perilaku runtime KSU/DroidSpaces.

## 6. Risiko yang tersisa (perlu uji perangkat)

1. **Userspace stock vs kernel 7.3** — tree ini dirancang "android-mainline on
   stock OS" (kredensial upstream sendiri), tetapi kombinasi Android versi Anda
   (ro.build.version.release) perlu dicek; AK3 `supported.versions=16 - 17` dan
   `supported.vendorpatchlevels=2026-03 -`.
2. **Perilaku `INTEGRATE_MODULES`** saat vendor init `insmod` .ko stok 6.1
   (berharap driver in-tree jalan) — desain upstream, tetapi tetap butuh
   bukti `dmesg` dari perangkat.
3. **DTBO/DTS** — dtbo dari tree 7.3 mem-bypass vendor dtbo stok; kalau ada
   regresi sensor/termal, kembali ke zip 6.1.
4. **LTO/CFI** release build di runner 4-core — waktu & memori belum terukur.

## 7. Cara memakai

- CI: tab **Actions → build-avenia-gs101-mainline → Run workflow** (opsional isi
  `kernel_ref`/`publish=1`).
- Lokal (perangkat Anda): mount data yang diminta di chat, lalu langkah verifikasi
  `dmesg | grep -E 'Avenia|KernelSU|integrated'` setelah flash.
- Rollback: flash ulang `boot`, `vendor_boot`, `dtbo` dari backup (partisi lengkap,
  jangan sebagian) atau flash zip Avenia r25 jalur 6.1.

## 8. Perbaikan setelah build CI pertama (2026-11-30)

Dua kegagalan nyata ditemukan dari log artifact, bukan tebakan:

1. **`lib/base64.c` gagal di clang 23 (AOSP r639965)**
   `-Werror,-Wconstant-conversion`: ternary `INIT_1()` punya cabang
   `(v) - '0' + 52` yang untuk `v = 0x7f` bernilai 131, walau cabang itu tidak
   pernah diambil (guard `<= '9'`). Clang 23 menilai tiap operand cabang.
   Perbaikan: `patches-mainline/9102-lib-base64-s8-cast.patch` — cast `(s8)`
   eksplisit pada seluruh ekspresi (semantik identik; diuji 768 entri tabel
   old-vs-new `diff` = kosong). Terverifikasi compile: `make ... lib/base64.o`.
2. **Unduhan clang terpotong** (`gzip: unexpected end of file`) pada run manual
   → build berhenti sebelum kompilasi. Perbaikan: workflow mengunduh clang di
   step terpisah dengan `curl --retry-all-errors`, `gzip -t`, extract ulang, dan
   di-pin ke `clang-r639965` (input `clang_name`) lalu menyerahkan
   `CLANG_TOOLCHAIN_DIR` ke `build.sh`, sehingga tidak ada unduhan di tengah build.

Catatan: jalur 6.1 tidak terpengaruh — build 6.1 pada commit yang sama sukses.

## 9. Paritas Rust (binder Rust + ashmem Rust) — 2026-12-01

Default `raviole_defconfig` 7.3 memakai Rust binder/ashmem, jadi paritas penuh
menuntut `CONFIG_RUST=y`. Tanpa toolchain Rust, Kconfig membuang `RUST` diam-diam
dan kernel terbit tanpa binder sama sekali (run 5: 0 string binderfs/hwbinder).
Percobaan pertama memakai binder C; sekarang dikembalikan ke Rust.

**Syarat yang dipasang di CI (semua di-pin):**

| Komponen | Versi | Catatan |
|---|---|---|
| `rustc` | 1.100.1 (stable, 2026-11-25) | `--profile minimal` + komponen `rust-src` |
| `bindgen` | 0.72.1 | wajib ≥0.72.1 bila libclang ≥22 (`rust_is_available.sh`) |
| libclang | dari AOSP clang yang dipakai build (`clang-r639965/lib/libclang.so`) | `LIBCLANG_PATH` + `LD_LIBRARY_PATH` |

Preflight `scripts/rust_is_available.sh` dijalankan sebelum build; bila gagal,
CI merah sebelum menghabiskan 12 menit kompilasi.

**Verifikasi lokal (clang 19.1.7 + rustc 1.100.1 + bindgen 0.72.1):**

```
make rustavailable            -> "Rust is available!"
make rust/                    -> rust/kernel.o, exports_*.h, built-in.a   EXIT:0
make drivers/android/binder/  -> rust_binder_main.o, rust_binderfs.o,
                                 rust_binder_events.o, rust_binder_hooks.o EXIT:0
.config                       -> CONFIG_RUST=y, CONFIG_ASHMEM_RUST=y,
                                 CONFIG_ANDROID_BINDER_IPC_RUST=y,
                                 CONFIG_CFI=y,
                                 CONFIG_HAVE_CFI_ICALL_NORMALIZE_INTEGERS_RUSTC=y,
                                 # CONFIG_ANDROID_BINDER_IPC is not set
```

**Quality gate** kini menuntut `CONFIG_RUST`, `CONFIG_ANDROID_BINDER_IPC_RUST`,
`CONFIG_ASHMEM_RUST` semua `=y`, dan **menolak** bila binder C aktif.

**Biaya:** unduhan rustup ±250 MB + `cargo install bindgen-cli` ±2–3 menit
(di-cache lewat `actions/cache` pada `.rustup` + `.cargo`); runner tetap di bawah
kuota disk setelah pembersihan awal.

**Hasil run 9 (`46524311854`, workflow_dispatch, sukses) — terverifikasi dari artifact:**

```
meta.json : "binder": "rust", "rust": {"CONFIG_RUST": true,
            "CONFIG_ASHMEM_RUST": true, "rustc": "rustc 1.100.1",
            "bindgen": "bindgen 0.72.1"}, kernel_release 7.3.0-Avenia-ybrt
Image     : rust_binder=9, drivers/android/binder/process.rs=24,
            binderfs=5, hwbinder=1, vndbinder=1,
            binder,hwbinder,vndbinder=1, CFI failure=3
dtb       : md5 65f43ca5… (identik dengan 86hm)   dtbo.img 2.867.944 B
sha256 inner zip: 067c8bca30d95471067d746afd80eecf1a85b0b02d817ff774fced557fa2100e
```

Angka `rust_binder`/`binderfs`/`hwbinder`/`vndbinder` sama persis dengan kernel
86hm 7.3 (9/5/1/1), jadi jalur Rust kini setara dengan build upstream.
