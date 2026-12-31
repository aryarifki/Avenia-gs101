# Changelog — Avenia Kernel (gs101)

Digenerate otomatis oleh CI. Setiap entri = satu rilis GitHub.

## r44 — 2026-12-31

Build `403a5ffb0e79` · event `workflow_dispatch` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `6e0e1b84` | `6e0e1b84` |
| Driver KernelSU (`KernelSU@fork`) | `3f68e878` | `3f68e878` |
| Skrip build (`scripts`) | `e65f6401` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `f6162979` | `f6162979` |

- `403a5ff` sync(droidspaces): requirement GKI dari upstream 0fd9cc57c4f87491b045b8089ea73e35a244ba6f _(2026-12-31)_
- `50bb62c` sync(droidspaces): requirement GKI dari upstream c071f8ade1d64ac6815235c6a688ec2e2f76f30d _(2026-12-26)_
- `5a6696d` sync(droidspaces): requirement GKI dari upstream 9a06ba91eb90ba228bd0bcae6ca62844318f0792 _(2026-12-25)_
- `d9bde36` sync(droidspaces): requirement GKI dari upstream 0595f961392fe755ef0da6dacc592064d41cc3a7 _(2026-12-16)_
- `48a2bf2` sync(droidspaces): requirement GKI dari upstream 7a4822dc5996bec1d01eb2627960c41b1ed482a1 _(2026-12-13)_
- `ef25866` sync(droidspaces): requirement GKI dari upstream 19520652a238d860faebc1b4115a16e11b757dd2 _(2026-12-12)_
- `17c52ed` sync(droidspaces): requirement GKI dari upstream 7103b9f8aa9f2b45560b52b696c722d5a6ec1e6e _(2026-12-10)_
- `0845b10` docs: standardize README structure, TOC, badges, and headings _(2026-12-10)_
- `863f31a` sync(droidspaces): requirement GKI dari upstream 0fbda4015a33543162269fd229e08634934d2297 _(2026-12-07)_
- `f13af65` sync(droidspaces): requirement GKI dari upstream 7bf4efabf8b8ce9a23feabbb323a79c28bb38672 _(2026-12-06)_
- `b16d48c` sync(droidspaces): requirement GKI dari upstream 624c9c55c59a7187f84ec8bb6d01865d46506024 _(2026-12-05)_
- `998223e` sync(droidspaces): requirement GKI dari upstream cddfb8c099314f27acee8e2146796534bc149925 _(2026-12-04)_
- `fe4ef37` docs(mainline): catat hasil run 9 — binder Rust aktif, paritas string dengan 86hm _(2026-12-01)_
- `6b6ed00` fix(mainline): ekspor RUSTC/BINDGEN untuk preflight rust_is_available _(2026-12-01)_
- `c2e0376` fix(mainline): ekspor LIBCLANG_PATH sebelum preflight rust_is_available _(2026-12-01)_
- `624bd16` feat(mainline): binder Rust + ashmem Rust — paritas penuh dengan default tree _(2026-12-01)_
- `bfddc48` fix(mainline): aktifkan binder C — image 7.3 sebelumnya terbit TANPA binder _(2026-11-30)_
- `0fd0c85` fix(mainline): aktifkan CONFIG_CFI (kCFI) + gate hardening release 7.3 _(2026-11-30)_
- `18ce3f8` fix(mainline): smoke test terima 7.3 + simpan kernel_release di meta _(2026-11-30)_
- `e6a0c93` ci(6.1): jangan rebuild jalur 6.1 saat configs/avenia-mainline.fragment berubah _(2026-11-30)_
- `9a40637` fix(mainline): lib/base64 cast s8 (clang 23 -Wconstant-conversion) + pin & verifikasi AOSP clang _(2026-11-30)_

```
c934e85bf30c68cf27ea0170a4090e3a69cb929cf696af7411d6a64b4ad32faa  Avenia-gs101-ksu-release.zip
```
## r28 — 2026-11-30

Build `7bec6eda9ed6` · event `push` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `6e0e1b84` | `6e0e1b84` |
| Driver KernelSU (`KernelSU@fork`) | `3f68e878` | `3f68e878` |
| Skrip build (`scripts`) | `e65f6401` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `f6162979` | `f6162979` |

- `7bec6ed` feat(mainline): jalur build Linux 7.3 dari gs101_mainline _(2026-11-30)_
- `953c17c` sync(droidspaces): requirement GKI dari upstream 77e63323c937ae69e260aa8432d6f664997312c1 _(2026-11-24)_

```
8081a652e4688494228175442b3966b18b078ca980c95a1857ff197e1ce49f63  Avenia-gs101-ksu-release.zip
```
## r25 — 2026-11-16

Build `acbab935d001` · event `schedule` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `5c88ae89` | `6e0e1b84` |
| Driver KernelSU (`KernelSU@fork`) | `3f68e878` | `3f68e878` |
| Skrip build (`scripts`) | `e65f6401` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `f6162979` | `f6162979` |

- Tidak ada perubahan pada repo CI sejak rilis sebelumnya.

```
4617da40a64aa8ed31389b1d5772535784fbb8d3a4b6eaa2a7a2d4979c044ed3  Avenia-gs101-ksu-release.zip
```
## r24 — 2026-11-09

Build `daa655f697aa` · event `schedule` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `5edebf2b` | `5c88ae89` |
| Driver KernelSU (`KernelSU@fork`) | `3f68e878` | `3f68e878` |
| Skrip build (`scripts`) | `e65f6401` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `f6162979` | `f6162979` |

- Tidak ada perubahan pada repo CI sejak rilis sebelumnya.

```
19482086efa62450afc8f84bfcdd1542bd413e40afc1fe9770b37040d4137bae  Avenia-gs101-ksu-release.zip
```
## r23 — 2026-11-08

Build `059049390fdf` · event `workflow_dispatch` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `5edebf2b` | `5edebf2b` |
| Driver KernelSU (`KernelSU@fork`) | `3f68e878` | `3f68e878` |
| Skrip build (`scripts`) | `e65f6401` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `f6162979` | `f6162979` |

- `0590493` sync(droidspaces): requirement GKI dari upstream cdadb9eb5d0f86aacffff60776333e6f6b73a30a _(2026-11-08)_
- `9bb51d4` sync(droidspaces): requirement GKI dari upstream cea978d58037568e7cba26c0c201b1de08f4b210 _(2026-11-06)_
- `965227e` sync(droidspaces): requirement GKI dari upstream 6659b5b5f96d7d8dcd86033b5a42a3fcc364bbf9 _(2026-11-05)_
- `f564aa2` sync(droidspaces): requirement GKI dari upstream b01a81197f57115da465af6ef196f65a2bd10c27 _(2026-11-04)_
- `3fdaaed` sync(droidspaces): requirement GKI dari upstream 58e3f4e2c909adc3d8bb2a5c9ac914591bb16725 _(2026-11-02)_
- `6add60e` sync(droidspaces): requirement GKI dari upstream d8e12c085cf4db44a4934cc8ab5ae905e2c6afe9 _(2026-10-31)_
- `47c0d65` sync(droidspaces): requirement GKI dari upstream c4cd876ba33a916b63bfef3dd0ccedb93cd13035 _(2026-10-30)_

```
1925e2083067927af1ca12ba70644af4571d6cd8fa326bfc61c164ae367cf825  Avenia-gs101-ksu-release.zip
```
## r15 — 2026-10-28

Build `322ce05acdd7` · event `workflow_dispatch` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `5edebf2b` | `5edebf2b` |
| Driver KernelSU (`KernelSU@fork`) | `3f68e878` | `3f68e878` |
| Skrip build (`scripts`) | `e65f6401` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `f6162979` | `f6162979` |

- `322ce05` sync(droidspaces): requirement GKI dari upstream 4344dc5fc4ab981f1cf2df54c93bf32a6ebbdc85 _(2026-10-28)_
- `9e42ae6` test(ci): smoke test artefak zip sebelum upload/rilis _(2026-10-26)_

```
4b5163cc8641c758c1db15937ca68682ca1c3dec333556733b4ca2de9246e662  Avenia-gs101-ksu-release.zip
```
## r13 — 2026-10-26

Build `8045ece954f5` · event `push` · `Avenia-gs101-ksu-release.zip`

| Komponen | Sebelumnya | Sekarang |
|---|---|---|
| Kernel tree (`guacamole_sickness`) | `—` | `5edebf2b` |
| Driver KernelSU (`KernelSU@fork`) | `—` | `3f68e878` |
| Skrip build (`scripts`) | `—` | `e65f6401` |
| Pembungkus flash (`AnyKernel3`) | `—` | `f6162979` |

- `8045ece` fix(ci): resolusi simbol Kconfig + alias nama lama — build #12 merah _(2026-10-26)_
- `c43dcc1` docs: matriks fitur DroidSpaces, batas kABI, dan konflik SUSFS _(2026-10-26)_
- `235989e` ci: hardening pipeline + changelog lengkap + sinkronisasi DroidSpaces otomatis _(2026-10-26)_

```
4567406dd8ef7e29a98d1564db51d2eea565ae879567fb1edea1cf0d0a3d7163  Avenia-gs101-ksu-release.zip
```
