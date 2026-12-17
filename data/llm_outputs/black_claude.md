# Black

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)
![Status](https://img.shields.io/badge/status-production%2Fstable-green.svg)

**The uncompromising code formatter.**

_Black_ adalah formatter kode Python. Menurut metadata proyek (`CITATION.cff`), dengan memakainya Anda menyerahkan kendali atas detail pemformatan manual. Sebagai gantinya Anda mendapat kecepatan, determinisme, dan bebas dari keluhan `pycodestyle` soal format. Kode yang sudah di-_blacken_ terlihat sama di proyek mana pun, dan _Black_ menghasilkan diff sekecil mungkin sehingga code review lebih cepat.

> Dokumentasi lengkap: <https://black.readthedocs.io/>

---

## Daftar Isi

1. [Fitur Utama](#fitur-utama)
2. [Prasyarat](#prasyarat)
3. [Instalasi](#instalasi)
4. [Cara Penggunaan](#cara-penggunaan)
5. [Konfigurasi](#konfigurasi)
6. [Integrasi](#integrasi)
7. [Arsitektur](#arsitektur)
8. [Metadata Paket](#metadata-paket)
9. [Pengembangan & Kontribusi](#pengembangan--kontribusi)
10. [Keamanan](#keamanan)
11. [Lisensi](#lisensi)
12. [Penulis & Kontak](#penulis--kontak)
13. [Sitasi](#sitasi)

---

## Fitur Utama

Seluruh daftar berikut diturunkan dari kode sumber dan metadata yang tersedia.

- **Formatter kode Python** dengan perintah CLI `black`.
- **Mendukung stub file (`.pyi`)** dan **Jupyter Notebook (`.ipynb`)**. Pola file default adalah `(\.pyi?|\.ipynb)$`. Dukungan notebook memerlukan extra `jupyter`.
- **Lebar baris default 88 karakter** (`DEFAULT_LINE_LENGTH = 88`).
- **Normalisasi string dan _magic trailing comma_**, keduanya aktif secara default dan dapat dimatikan lewat opsi `Mode`.
- **Mode `preview` dan `unstable`.** Fitur preview didefinisikan sebagai enum `Preview`. Fitur `string_processing` termasuk fitur _unstable_.
- **Pemformatan sebagian** lewat `--line-ranges`, serta direktif `# fmt: off` / `# fmt: skip` (disebut dalam `CHANGES.md`).
- **Deteksi versi target Python.** Fitur sintaks per versi (mis. f-string, pattern matching, `except*`, type parameters, t-string, dan lainnya) didefinisikan di `src/black/mode.py` untuk `PY33` hingga `PY315`. Versi target juga dapat disimpulkan dari `requires-python` di `pyproject.toml` proyek pengguna.
- **Cache hasil format** yang berbasis ukuran file, `mtime`, dan hash SHA-256, dengan invalidasi berdasarkan konfigurasi (`Mode`).
- **Penemuan root proyek otomatis** lewat direktori yang berisi `.git`, `.hg`, atau `pyproject.toml` dengan seksi `[tool.black]`. Pola di `.gitignore` juga dihormati.
- **Server HTTP `blackd`** (extra `d`) dan klien/CLI `blackd-format`.
- **GitHub Action** (`action.yml`) untuk menjalankan _Black_ di CI.
- **Image Docker** (`Dockerfile`).
- **Plugin Vim/Neovim** (`plugin/black.vim`, `autoload/black.vim`).
- **Parser sendiri** berbasis `blib2to3` (fork lib2to3) yang disertakan di dalam paket.
- **Build opsional dikompilasi dengan mypyc** untuk performa (dikonfigurasi di `pyproject.toml`).

---

## Prasyarat

| Komponen | Keterangan |
| --- | --- |
| Python | `>= 3.11` (`requires-python`). `CHANGES.md` mencatat dukungan runtime Python 3.10 telah dihentikan. |
| Sistem operasi | _OS Independent_ (classifier paket). Wheel dibangun untuk Linux (tanpa musl), Windows, dan macOS, hanya 64-bit. |
| Implementasi Python | CPython untuk wheel terkompilasi. `tox.ini` juga memiliki env `pypy3`. |
| Plugin Vim | Vim 7.0+ dengan dukungan `python3` (Python 3.11+). |

---

## Instalasi

Nama paket di PyPI adalah `black`.

```bash
pip install black
```

Instalasi dengan _extras_ (semuanya terdefinisi di `pyproject.toml`):

```bash
pip install "black[colorama]"   # output terminal berwarna di Windows (colorama>=0.4.3)
pip install "black[jupyter]"    # dukungan Jupyter Notebook (ipython, tokenize-rt)
pip install "black[d]"          # server HTTP blackd (aiohttp>=3.10)
pip install "black[uvloop]"     # event loop uvloop (winloop di Windows)
```

Instalasi dari sumber (untuk pengembangan), mengikuti `tox.ini`:

```bash
pip install -e ".[d]"
```

### Docker

`Dockerfile` membangun wheel di tahap _builder_ (basis `python:3.15-slim`), memasang `black[colorama,d,uvloop]`, lalu menyalin virtualenv ke image akhir. Perintah default image adalah `/opt/venv/bin/black`.

```bash
docker build -t black .
```

> Tag image resmi di registry tidak dapat dipastikan dari kode sumber.

---

## Cara Penggunaan

### Command line

Perintah di bawah ini muncul dalam materi sumber (`black`, `black --check`, `--diff`, `--help`, `--stdin`/`-`, `--line-ranges`):

```bash
# Memformat file atau direktori
black path/ke/file_atau_direktori

# Hanya memeriksa tanpa mengubah file (exit code non-nol bila ada yang akan berubah)
black --check .

# Menampilkan diff
black --check --diff .

# Membaca dari stdin (output ke stdout)
cat kode.py | black -

# Melihat semua opsi
black --help
```

> Daftar lengkap seluruh opsi CLI berada di `src/black/__init__.py` yang tidak termasuk dalam materi yang diberikan. Gunakan `black --help` atau dokumentasi resmi.

### Sebagai library Python

Fungsi berikut dipakai oleh `scripts/fuzz.py` dan plugin Vim:

```python
import black

source = "x = {  'a':1,'b':2 }\n"

mode = black.FileMode(line_length=88)   # parameter lain: string_normalization,
                                        # preview, is_pyi, magic_trailing_comma, ...
formatted = black.format_str(source, mode=mode)
print(formatted)
```

Fungsi lain yang terlihat dalam kode: `black.format_file_contents(src, fast=..., mode=...)` (melempar `black.NothingChanged` bila tidak ada perubahan), `black.assert_equivalent`, dan `black.assert_stable`.

### `blackd` (server HTTP)

```bash
pip install "black[d]"
blackd
```

Entry point `blackd` dan `blackd-format` didefinisikan di `pyproject.toml`. Detail endpoint dan header HTTP tidak dapat dipastikan dari materi (file `src/blackd/*` tidak termasuk).

### GitHub Action

Berdasarkan `action.yml`:

```yaml
name: Lint
on: [push, pull_request]

jobs:
  black:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: psf/black@stable
        with:
          options: "--check --diff"
          src: "."
```

> Nilai `uses:` di atas (`psf/black@stable`) adalah contoh yang disesuaikan dengan URL repositori di metadata. Pin versi yang sesuai dengan kebutuhan Anda.

Input yang tersedia:

| Input | Default | Deskripsi |
| --- | --- | --- |
| `options` | `--check --diff` | Opsi yang diteruskan ke Black |
| `src` | `.` | Sumber yang diformat |
| `jupyter` | `false` | Sertakan file Jupyter Notebook |
| `version` | `""` | Spesifier versi (PEP 440), mis. `21.5b1` |
| `use_pyproject` | `false` | Baca versi Black dari `pyproject.toml` (tidak dapat digabung dengan `version`) |
| `summary` | `true` | Tambahkan output ke ringkasan workflow |
| `output-file` | `""` | Tulis output Black juga ke file |
| `black_args` | `""` | **Deprecated**. Gunakan `options` + `src` |

Output: `is_formatted`, `change_count`, `same_count`, `failure_count`.

Dengan `use_pyproject: true`, versi dibaca dari `tool.black.required-version`. Jika tidak ada, versi dicari di `dependency-groups`, `project.dependencies`, atau `project.optional-dependencies`.

### Plugin Vim / Neovim

Perintah yang tersedia: `:Black`, `:BlackUpgrade`, `:BlackVersion`.

Variabel konfigurasi (nilai default dari `plugin/black.vim`):

| Variabel | Default |
| --- | --- |
| `g:black_virtualenv` | `~/.vim/black` (Neovim: `~/.local/share/nvim/black`) |
| `g:black_use_virtualenv` | `1` |
| `g:black_fast` | `0` |
| `g:black_linelength` | `88` |
| `g:black_skip_string_normalization` | `0` |
| `g:black_skip_magic_trailing_comma` | `0` |
| `g:black_quiet` | `0` |
| `g:black_target_version` | `""` |
| `g:black_preview` | `0` |

Pada pemakaian pertama, plugin menyiapkan virtualenv dan memasang Black dengan `pip`. Nilai di `pyproject.toml` proyek (`[tool.black]`) menimpa variabel Vim.

---

## Konfigurasi

_Black_ membaca konfigurasi dari `pyproject.toml` pada seksi `[tool.black]`. Contoh dari repositori ini:

```toml
[tool.black]
line-length = 88
target-version = ["py310"]
include = '\.pyi?$'
extend-exclude = '''
/(
    # The following are specific to Black, you probably don't want those.
    tests/data/
    | profiling/
)
'''
```

Catatan dari kode sumber:

- File `pyproject.toml` hanya dianggap penanda root proyek jika memuat seksi `[tool.black]`.
- Jika tidak ada `pyproject.toml` di root proyek, Black mencari konfigurasi pengguna: `~\.black` di Windows, atau `$XDG_CONFIG_HOME/black` (default `~/.config/black`) di Linux dan sistem lain.
- Jika `target-version` tidak diatur, Black dapat menyimpulkannya dari `project.requires-python` di `pyproject.toml`.
- Direktori cache dapat diubah lewat variabel lingkungan **`BLACK_CACHE_DIR`**. Default-nya adalah direktori cache pengguna (`platformdirs`) di bawah `black/<versi>`.
- Pola exclude default (`DEFAULT_EXCLUDES`) mencakup antara lain `.git`, `.hg`, `.venv`, `.tox`, `.mypy_cache`, `.pytest_cache`, `.ruff_cache`, `__pypackages__`. Daftar lengkapnya ada di `src/black/const.py`.

---

## Integrasi

| Integrasi | Lokasi di repositori |
| --- | --- |
| GitHub Action | `action.yml`, `action/main.py` |
| Docker | `Dockerfile` |
| Vim / Neovim | `plugin/black.vim`, `autoload/black.vim` |
| Server HTTP | `src/blackd/`, `src/blackd_format/` |
| Validasi skema `pyproject.toml` | entry point `validate_pyproject.tool_schema` → `black.schema:get_schema` |

---

## Arsitektur

Struktur folder (disederhanakan dari materi yang diberikan):

```
.
├── action/                 # Logika GitHub Action (main.py)
├── autoload/, plugin/      # Plugin Vim/Neovim
├── profiling/              # Skrip data untuk profiling (dikecualikan dari sdist)
├── scripts/                # Skrip pemeliharaan: fuzz, release, generate_schema,
│                           #   make_width_table, diff_shades_gha_helper, dll.
├── src/
│   ├── black/              # Paket utama formatter
│   ├── blackd/             # Server HTTP (+ client.py, middlewares.py)
│   ├── blackd_format/      # Entry point CLI blackd-format
│   ├── blib2to3/           # Parser (fork lib2to3): Grammar.txt, pygram.py, pytree.py, pgen2/
│   └── _black_version.pyi  # Stub versi (versi dihasilkan saat build)
├── action.yml  Dockerfile  tox.ini  pyproject.toml
├── CHANGES.md  CONTRIBUTING.md  SECURITY.md  CITATION.cff  AUTHORS.md  LICENSE
```

Modul inti di `src/black/` yang isinya terlihat dalam materi:

| Modul | Peran |
| --- | --- |
| `mode.py` | Dataclass `Mode`, enum `TargetVersion`, `Feature`, dan `Preview`; pemetaan versi Python ke fitur sintaks; pembuatan kunci cache |
| `const.py` | Konstanta: lebar baris default, pola include/exclude default, placeholder stdin |
| `files.py` | Penemuan root proyek, pencarian dan parsing `pyproject.toml`, inferensi versi target, penanganan `.gitignore` |
| `cache.py` | Cache hasil format (`pickle`), invalidasi lewat `mtime`/ukuran/hash |
| `nodes.py` | Utilitas pohon `Node`/`Leaf` (blib2to3), kelas `Visitor`, aturan spasi (`whitespace()`) |
| `lines.py` | Representasi baris logis (isi tidak dirinci di sini) |
| `debug.py` | `DebugVisitor` untuk mencetak pohon parse |
| `rusty.py` | Tipe `Ok` / `Err` / `Result` bergaya Rust untuk penanganan error |

Modul lain yang ada di struktur folder (`brackets`, `comments`, `concurrency`, `handle_ipynb_magics`, `linegen`, `numerics`, `output`, `parsing`, `ranges`, `report`, `schema`, `strings`, `trans`, `_width_table`) isinya **tidak termasuk dalam materi**, sehingga peran pastinya tidak dideskripsikan di sini selain apa yang tersirat dari namanya.

---

## Metadata Paket

| Kolom | Nilai |
| --- | --- |
| Nama | `black` |
| Deskripsi | The uncompromising code formatter. |
| Versi | Dinamis, diturunkan dari VCS (`hatch-vcs`); nomor versi spesifik tidak dapat dipastikan dari materi |
| Lisensi | MIT |
| Python | `>=3.11` (classifier: 3.11 – 3.15) |
| Build backend | `hatchling` (+ `hatch-vcs`, `hatch-fancy-pypi-readme`) |
| Status | Development Status :: 5 - Production/Stable |
| Keywords | automation, autopep8, formatter, gofmt, pyfmt, rustfmt, yapf |
| Repositori | <https://github.com/psf/black> |
| Dokumentasi | <https://black.readthedocs.io/> |
| Changelog | <https://github.com/psf/black/blob/main/CHANGES.md> |
| Issue tracker | <https://github.com/psf/black/issues> |

### Dependensi runtime

```
click>=8.0.0
mypy-extensions>=0.4.3
packaging>=22.0
pathspec>=1.0.0
platformdirs>=2
pytokens~=0.4.0
```

### Dependensi opsional (extras)

| Extra | Isi |
| --- | --- |
| `colorama` | `colorama>=0.4.3` |
| `uvloop` | `uvloop>=0.15.2` (non-Windows), `winloop>=0.5.0` (Windows) |
| `d` | `aiohttp>=3.10` |
| `jupyter` | `ipython>=7.8.0`, `tokenize-rt>=3.2.0` |

### Entry point (`[project.scripts]`)

| Perintah | Target |
| --- | --- |
| `black` | `black:patched_main` |
| `blackd` | `blackd:patched_main` (extra `d`) |
| `blackd-format` | `blackd_format:main` |

---

## Pengembangan & Kontribusi

Kontribusi disambut. Panduan resmi ada di:

- [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Dokumentasi kontribusi: <https://black.readthedocs.io/en/latest/contributing/>

Beberapa petunjuk dari konfigurasi repositori:

- **Dependency groups** (`pyproject.toml`): `dev`, `tests`, `cov-tests`, `coverage`, `tox`, `docs`, `fuzz`, `hatch`, `cibw`, `pyinstaller`, `diff-shades`, `diff-shades-comment`, `release`, `width-table`.
- **Pengujian** memakai `pytest` (dengan `pytest-xdist`) dan dijalankan lewat `tox`. Env yang terdefinisi di `tox.ini`: `py311`–`py315`, `pypy3` (dengan varian `ci-`), `fuzz`, `run_self`, `generate_schema`.

  ```bash
  pip install tox
  tox -e py311         # contoh: uji dengan Python 3.11
  tox -e run_self      # black --check pada repositori ini sendiri
  tox -e fuzz          # uji berbasis properti (Hypothesis/Hypothesmith)
  ```

- **Gaya kode:** repositori memformat dirinya dengan Black (mode `unstable = true`), mengurutkan impor dengan `isort` (profil `black`), dan memeriksa tipe dengan `mypy` (mode `strict`).
- **Changelog:** setiap perubahan dicatat di `CHANGES.md` di bawah bagian "Unreleased", dengan **nomor PR** (bukan nomor issue).
- **Skema konfigurasi** dihasilkan dengan `python scripts/generate_schema.py` (lihat env `generate_schema`).
- **Rilis** dibantu oleh `scripts/release.py`.

---

## Keamanan

Hanya versi stabil terbaru (non-prarilis) yang didukung. Untuk melaporkan kerentanan, gunakan [kontak keamanan Tidelift](https://tidelift.com/security). Tidelift akan mengoordinasikan perbaikan dan pengungkapan. Lihat [`SECURITY.md`](SECURITY.md).

---

## Lisensi

Dirilis di bawah **Lisensi MIT**. Hak cipta (c) 2018 Łukasz Langa. Teks lengkap ada di [`LICENSE`](LICENSE).

Paket `blib2to3` memiliki berkas `LICENSE`-nya sendiri di `src/blib2to3/LICENSE`. Isinya tidak termasuk dalam materi yang diberikan.

---

## Penulis & Kontak

- **Pembuat dan penulis utama:** [Łukasz Langa](mailto:lukasz@langa.pl)
- **Maintainer** (menurut `AUTHORS.md`): Carol Willing, Carl Meyer, Jelle Zijlstra, Mika Naylor, Zsolt Dollenstein, Cooper Lees, Richard Si, Felix Hildén, Batuhan Taskaya, dan Shantanu Jain.
- Daftar kontributor lengkap ada di [`AUTHORS.md`](AUTHORS.md).
- Pelaporan bug dan diskusi: <https://github.com/psf/black/issues>

---

## Sitasi

Jika Anda memakai perangkat lunak ini, silakan mengutipnya dengan metadata dari [`CITATION.cff`](CITATION.cff):

```yaml
title: "Black: The uncompromising Python code formatter"
authors:
  - family-names: Langa
    given-names: Łukasz
  - name: "contributors to Black"
repository-code: "https://github.com/psf/black"
license: MIT
```

---

_README ini disusun hanya dari sebagian kode sumber (file melebihi batas ukuran dan sebagian terpotong). Bagian yang tidak dapat dipastikan ditandai secara eksplisit di atas._