# Requests

**Python HTTP for Humans.**

## Deskripsi
Requests adalah pustaka HTTP Python yang elegan dan sederhana, dirancang untuk kemudahan penggunaan oleh manusia. Pustaka ini menangani kerumitan pembuatan permintaan HTTP, memungkinkan pengembang untuk fokus pada logika aplikasi mereka.

## Prasyarat
- **Python**: >= 3.10
- **Dependensi Utama**:
  - `charset_normalizer>=2,<4`
  - `idna>=2.5,<4`
  - `urllib3>=1.26,<3`
  - `certifi>=2023.5.7`

## Instalasi
Instalasi dapat dilakukan melalui PyPI menggunakan `pip`:

```bash
pip install requests
```

### Dependensi Opsional
Untuk fitur tambahan, Anda dapat menginstal dengan *extras*:
- Dukungan SOCKS proxy: `pip install "requests[socks]"` (memerlukan `PySocks>=1.5.6, !=1.5.7`)
- Dukungan deteksi karakter `chardet` pada Python 3: `pip install "requests[use_chardet_on_py3]"` (memerlukan `chardet>=3.0.2,<8`)

## Cara Penggunaan
Berikut adalah contoh dasar penggunaan API Requests:

```python
import requests

# Mengirim permintaan GET
req = requests.request('GET', 'https://httpbin.org/get')
print(req)  # Output: <Response [200]>

# Menggunakan metode shorthand
response = requests.get('https://httpbin.org/get', params={'key': 'value'})
print(response.json())
```

Metode HTTP yang didukung secara langsung melalui modul `requests.api`:
- `requests.get()`
- `requests.post()`
- `requests.put()`
- `requests.patch()`
- `requests.delete()`
- `requests.head()`
- `requests.options()`
- `requests.request()` (untuk metode kustom)

## Fitur Utama
Berdasarkan kode sumber dan riwayat rilis, fitur utama meliputi:
1. **Dukungan Tipe Inline**: Kompatibel penuh dengan `mypy`, `pyright`, dan `ty` (sejak versi 2.34.0).
2. **Otentikasi**: Mendukung Basic, Digest, dan Custom HTTP Auth.
3. **Manajemen Sesi**: `Session` object untuk mempertahankan cookie dan menggunakan kembali koneksi (Connection Pooling).
4. **Pengunggahan File**: Dukungan *multipart encoding* untuk pengunggahan file.
5. **Timeout**: Konfigurasi *connect* dan *read* timeout.
6. **Verifikasi SSL/TLS**: Verifikasi sertifikat server secara default menggunakan `certifi`.
7. **Dekompresi Konten Otomatis**: Termasuk dukungan kompresi Brotli (jika paket `brotli` atau `brotlicffi` diinstal).
8. **Penanganan Proxy**: Dukungan pemetaan proxy per-protokol dan bypass proxy.

## Arsitektur
Struktur paket utama berada di dalam direktori `src/requests/`, yang mencerminkan modularitas pustaka:
- `api.py`: Antarmuka publik tingkat tinggi (`get`, `post`, `request`, dll.).
- `sessions.py`: Implementasi objek `Session` untuk manajemen status dan koneksi.
- `models.py`: Objek inti seperti `Request`, `PreparedRequest`, dan `Response`.
- `auth.py`: Penangan otentikasi (Basic, Digest, Proxy).
- `adapters.py`: Adapter transportasi (misalnya, `HTTPAdapter`).
- `cookies.py`: Penanganan cookie dan integrasi `CookieJar`.
- `exceptions.py`: Hierarki pengecualian khusus Requests.
- `utils.py` & `_internal_utils.py`: Fungsi utilitas internal dan publik.
- `structures.py`: Struktur data khusus seperti `CaseInsensitiveDict`.
- `py.typed`: Penanda bahwa pustaka ini mendukung *type checking* (PEP 561).

## Panduan Kontribusi & Pengujian
Repositori ini menyediakan alat otomatisasi melalui `Makefile` dan `tox.ini` untuk pengembang:

1. **Inisialisasi lingkungan pengembangan**:
   ```bash
   make init
   ```
2. **Menjalankan pengujian**:
   ```bash
   make test
   # Atau dengan cakupan kode (coverage)
   make coverage
   ```
3. **Pengujian lintas versi Python**:
   Menggunakan `tox` dengan lingkungan `py{310,311,312,313,314}`.
4. **Membangun dokumentasi**:
   ```bash
   make docs
   ```

Alat pengujian utama yang digunakan adalah `pytest` (versi >= 3), bersama dengan `pytest-cov`, `pytest-mock`, dan `pytest-httpbin`.

## Lisensi
Distribusikan di bawah lisensi **Apache License 2.0**.
Copyright 2019 Kenneth Reitz. Lihat file `LICENSE` dan `NOTICE` untuk detail lengkap syarat dan ketentuan.

## Penulis & Kontak
- **Pencipta**: Kenneth Reitz (`me@kennethreitz.org`)
- **Pemelihara (Maintainers)**:
  - Ian Stapleton Cordasco (`graffatcolmingov@gmail.com`)
  - Nate Prewitt (`nate.prewitt@gmail.com`)

## Metadata Paket
- **Nama**: `requests`
- **Versi**: Dinamis (diambil dari `requests.__version__.__version__`)
- **URL Dokumentasi**: https://requests.readthedocs.io
- **URL Sumber**: https://github.com/psf/requests
- **Klasifikasi**: Production/Stable, OS Independent, mendukung CPython dan PyPy.