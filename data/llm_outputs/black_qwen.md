# Black

**The uncompromising Python code formatter.**

Black adalah pemformat kode Python yang tidak kompromi. Dengan menggunakannya, Anda setuju untuk menyerahkan kontrol atas hal-hal sepele dalam pemformatan manual. Sebagai gantinya, Black memberikan kecepatan, determinisme, dan kebebasan dari teguran `pycodestyle` mengenai pemformatan. Anda akan menghemat waktu dan energi mental untuk hal-hal yang lebih penting. Kode yang diformat dengan Black akan terlihat sama terlepas dari proyek yang Anda baca.

## Tautan Penting

- **Dokumentasi**: https://black.readthedocs.io/
- **Repositori**: https://github.com/psf/black
- **Changelog**: https://github.com/psf/black/blob/main/CHANGES.md
- **Issue Tracker**: https://github.com/psf/black/issues

## Prasyarat

- **Python**: `>=3.11` (Mendukung target versi Python 3.11 hingga 3.15).

## Instalasi

Black didistribusikan melalui PyPI. Anda dapat menginstalnya menggunakan `pip`:

```bash
pip install black
```

### Dependensi Opsional
Black menyediakan beberapa dependensi opsional untuk kasus penggunaan tertentu:
- `black[colorama]`: Untuk output terminal berwarna di Windows.
- `black[uvloop]`: Untuk performa loop event yang lebih cepat pada `blackd` (menggunakan `uvloop` di non-Windows, `winloop` di Windows).
- `black[d]`: Dependensi untuk menjalankan daemon `blackd` (`aiohttp>=3.10`).
- `black[jupyter]`: Dukungan untuk memformat Jupyter Notebook (`.ipynb`).

Contoh instalasi dengan dependensi opsional:
```bash
pip install "black[jupyter, colorama]"
```

## Cara Penggunaan

### Command Line Interface (CLI)
Perintah utama yang tersedia setelah instalasi adalah `black`.

Memformat semua file Python di direktori saat ini:
```bash
black .
```

Memeriksa pemformatan tanpa mengubah file (sering digunakan di CI/CD):
```bash
black --check --diff .
```

Konfigurasi dapat ditentukan melalui file `pyproject.toml` di bagian `[tool.black]`. Contoh konfigurasi:
```toml
[tool.black]
line-length = 88
target-version = ["py311"]
include = '\.pyi?$'
```

### Daemon Mode (`blackd`)
Black menyediakan daemon HTTP (`blackd`) untuk memformat kode dengan lebih cepat tanpa overhead startup CLI.
- Menjalankan daemon: `blackd`
- Klien CLI bawaan untuk `blackd`: `blackd-format`

### Integrasi Editor
- **Vim/Neovim**: Plugin tersedia di direktori `plugin/` dan `autoload/`. Dapat diupgrade melalui perintah `:BlackUpgrade` di Vim.
- **GitHub Actions**: Gunakan action resmi dari repositori ini untuk memformat atau memeriksa kode di workflow CI Anda.

## Fitur Utama

- **Deterministik**: Menghasilkan diff terkecil yang mungkin, membuat code review lebih cepat.
- **Dukungan Bahasa Luas**: Mendukung fitur Python modern hingga Python 3.15 (termasuk pattern matching, type params, t-strings, dll.).
- **Caching**: Menggunakan caching berbasis fitur untuk melewati file yang tidak berubah, meningkatkan kecepatan pemformatan.
- **Dukungan Jupyter**: Dapat memformat sel-sel dalam Jupyter Notebook (`.ipynb`).
- **Mode Preview & Unstable**: Menyediakan akses awal ke gaya pemformatan baru yang sedang dikembangkan.
- **Fuzz Testing**: Dilengkapi dengan pengujian berbasis properti (`scripts/fuzz.py`) menggunakan Hypothesis untuk memastikan keandalan parser dan formatter.

## Arsitektur Proyek

Struktur folder repositori ini mencerminkan pemisahan tanggung jawab yang jelas:

- `src/black/`: Inti logika pemformatan, termasuk parser, generator baris, penanganan cache, dan mode konfigurasi.
- `src/blackd/`: Implementasi server HTTP daemon untuk pemformatan jarak jauh.
- `src/blackd_format/`: Klien command-line ringan untuk berinteraksi dengan `blackd`.
- `src/blib2to3/`: Fork dari pustaka `lib2to3` yang digunakan untuk parsing kode Python.
- `action/`: Implementasi GitHub Action (`main.py`) untuk integrasi CI/CD.
- `plugin/` & `autoload/`: Skrip integrasi untuk editor Vim/Neovim.
- `scripts/`: Utilitas pengembangan internal (misalnya, `release.py`, `fuzz.py`, `generate_schema.py`).
- `profiling/`: Skrip untuk pengujian kinerja dan profiling.

## Metadata Paket

- **Nama**: `black`
- **Versi**: Dinamis (dikelola melalui VCS / `hatch-vcs`).
- **Lisensi**: MIT
- **Kata Kunci**: automation, autopep8, formatter, gofmt, pyfmt, rustfmt, yapf
- **Dependensi Utama**: `click>=8.0.0`, `mypy-extensions>=0.4.3`, `packaging>=22.0`, `pathspec>=1.0.0`, `platformdirs>=2`, `pytokens~=0.4.0`

## Panduan Kontribusi

Kami menyambut kontributor! Jika Anda ingin membuat proyek ini menjadi lebih baik, silakan baca panduan lengkapnya di file `CONTRIBUTING.md` atau di [dokumentasi kontribusi online](https://black.readthedocs.io/en/latest/contributing/).

Untuk pengujian lokal, proyek ini menggunakan `tox` dan `pytest`. Lingkungan pengujian mencakup pengujian cakupan (coverage), fuzzing, dan validasi tipe (mypy).

## Lisensi

Distributed under the **MIT License**.  
Copyright (c) 2018 Łukasz Langa.  
Lihat file `LICENSE` untuk detail lengkapnya.

## Penulis & Kontributor

Dikembangkan dan dipelihara oleh **Łukasz Langa** bersama dengan banyak kontributor luar biasa.  
Daftar lengkap penulis dan kontributor dapat dilihat di file `AUTHORS.md`.