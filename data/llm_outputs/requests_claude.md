# Requests

**Python HTTP for Humans.**

[![PyPI](https://img.shields.io/pypi/v/requests)](https://pypi.org/project/requests/)
[![Versi Python](https://img.shields.io/pypi/pyversions/requests)](https://pypi.org/project/requests/)
[![Lisensi](https://img.shields.io/badge/lisensi-Apache--2.0-blue)](LICENSE)

Requests adalah pustaka HTTP untuk Python yang dirancang agar mudah digunakan. Pustaka ini menyediakan fungsi tingkat tinggi (`get`, `post`, dll.), objek `Session`, penanganan autentikasi, cookie, proxy, verifikasi sertifikat TLS, serta decoding konten respons.

- Dokumentasi: <https://requests.readthedocs.io>
- Kode sumber: <https://github.com/psf/requests>

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Metadata Paket](#metadata-paket)
- [Pengembangan dan Kontribusi](#pengembangan-dan-kontribusi)
- [Lisensi](#lisensi)
- [Penulis dan Pemelihara](#penulis-dan-pemelihara)

## Fitur Utama

Berdasarkan kode sumber dan riwayat rilis (`HISTORY.md`):

- **Fungsi API tingkat tinggi** untuk metode HTTP `GET`, `OPTIONS`, `HEAD`, `POST`, `PUT`, `PATCH`, dan `DELETE`, ditambah `requests.request()` untuk metode apa pun.
- **Session** (`requests.Session`) untuk mengirim beberapa permintaan dengan konfigurasi bersama.
- **Parameter permintaan**: `params`, `data`, `json`, `headers`, `cookies`, `files` (multipart upload), `auth`, `timeout`, `allow_redirects`, `proxies`, `verify`, `stream`, dan `cert`.
- **Autentikasi**: `HTTPBasicAuth`, `HTTPProxyAuth`, dan `HTTPDigestAuth`, serta kelas dasar `AuthBase` untuk implementasi kustom.
- **Sistem hook**: hook `response` yang dijalankan terhadap respons yang dihasilkan.
- **Dukungan netrc** untuk kredensial (`requests.utils.get_netrc_auth`).
- **Sertifikat CA bawaan** dari paket `certifi`.
- **Hierarki exception** di `requests.exceptions` (antara lain `RequestException`, `HTTPError`, `ConnectionError`, `InvalidURL`, `JSONDecodeError`).
- **Deteksi encoding karakter** menggunakan `charset_normalizer` (atau `chardet` bila terpasang).
- **Kompresi Brotli** bila paket `brotli` atau `brotlicffi` terpasang (sejak 2.26.0).
- **Type hints inline** dan penanda `py.typed` (diperkenalkan pada 2.34.0), kompatibel dengan mypy, pyright, dan ty menurut catatan rilis.
- **Dukungan SOCKS proxy** melalui ekstra opsional `socks`.

## Prasyarat

- **Python >= 3.10** (`setup.py` akan berhenti dengan pesan galat pada versi yang lebih lama).
- Implementasi yang tercantum pada classifier: CPython dan PyPy.
- Versi Python yang tercantum pada classifier: 3.10, 3.11, 3.12, 3.13, 3.14, 3.15, serta Free Threading (Beta).
- Sistem operasi: *OS Independent*.

Dependensi runtime (dari `pyproject.toml`):

| Paket | Batasan versi |
| --- | --- |
| `charset_normalizer` | `>=2,<4` |
| `idna` | `>=2.5,<4` |
| `urllib3` | `>=1.26,<3` |
| `certifi` | `>=2023.5.7` |

## Instalasi

Paket ini didistribusikan melalui PyPI dengan nama `requests`:

```bash
pip install requests
```

Ekstra opsional yang didefinisikan di `pyproject.toml`:

```bash
# Dukungan SOCKS proxy (PySocks>=1.5.6, !=1.5.7)
pip install "requests[socks]"

# Menggunakan chardet (>=3.0.2,<8) untuk deteksi encoding
pip install "requests[use_chardet_on_py3]"
```

> Ekstra `security` bersifat *no-op* (tidak memasang dependensi tambahan).

## Cara Penggunaan

Contoh-contoh berikut disusun dari docstring dan signature fungsi pada kode sumber.

### Permintaan sederhana

```python
import requests

r = requests.get("https://httpbin.org/get", params={"kunci": "nilai"})
print(r.status_code)
print(r.headers)
print(r.text)
```

### Mengirim data dan JSON

```python
import requests

# Form-encoded
requests.post("https://httpbin.org/post", data={"nama": "budi"})

# Body JSON
requests.post("https://httpbin.org/post", json={"nama": "budi"})
```

### Metode HTTP lain

```python
import requests

requests.put("https://httpbin.org/put", data={"a": "b"})
requests.patch("https://httpbin.org/patch", data={"a": "b"})
requests.delete("https://httpbin.org/delete")
requests.head("https://httpbin.org/get")      # allow_redirects default False
requests.options("https://httpbin.org/get")
requests.request("GET", "https://httpbin.org/get")
```

### Timeout, autentikasi, dan verifikasi TLS

```python
import requests
from requests.auth import HTTPBasicAuth, HTTPDigestAuth

# Timeout: satu angka (detik) atau tuple (connect, read)
requests.get("https://httpbin.org/get", timeout=(3.05, 27))

# Autentikasi: tuple (Basic) atau objek auth
requests.get("https://httpbin.org/basic-auth/user/pass", auth=("user", "pass"))
requests.get("https://httpbin.org/basic-auth/user/pass", auth=HTTPBasicAuth("user", "pass"))
requests.get("https://httpbin.org/digest-auth/auth/user/pass", auth=HTTPDigestAuth("user", "pass"))

# verify: True (default), False, atau path ke CA bundle
requests.get("https://example.com", verify="/path/ke/ca-bundle.pem")
```

### Upload file (multipart)

```python
import requests

with open("laporan.pdf", "rb") as f:
    requests.post("https://httpbin.org/post", files={"file": f})

# Tuple: (nama_file, objek_file, content_type)
```

### Session

```python
import requests

s = requests.Session()
r = s.get("https://httpbin.org/get")
```

Fungsi tingkat atas seperti `requests.get()` secara internal membuat dan menutup `Session` untuk setiap panggilan.

### Menangani error

```python
import requests

try:
    r = requests.get("https://httpbin.org/get", timeout=5)
    data = r.json()
except requests.exceptions.JSONDecodeError:
    print("Respons bukan JSON yang valid")
except requests.exceptions.RequestException as e:
    print("Permintaan gagal:", e)
```

### Informasi untuk laporan bug

Modul `requests.help` mencetak informasi lingkungan (platform, versi Python, `urllib3`, `idna`, dll.) dalam format JSON:

```bash
python -m requests.help
```

## Arsitektur

Kode sumber berada di `src/requests/`.

| Modul | Keterangan |
| --- | --- |
| `api.py` | Fungsi API tingkat tinggi: `request`, `get`, `options`, `head`, `post`, `put`, `patch`, `delete`. |
| `sessions.py` | Kelas `Session` yang digunakan oleh `api.py`. |
| `models.py` | Objek utama: `Request`, `PreparedRequest`, `Response`. |
| `adapters.py` | Adapter transport (`HTTPAdapter` disebut dalam catatan rilis). |
| `auth.py` | Handler autentikasi: `AuthBase`, `HTTPBasicAuth`, `HTTPProxyAuth`, `HTTPDigestAuth`. |
| `cookies.py` | Utilitas cookie (mis. `cookiejar_from_dict`, `extract_cookies_to_jar`). |
| `hooks.py` | Sistem hook (`response` adalah satu-satunya hook yang tersedia). |
| `exceptions.py` | Kelas-kelas exception. |
| `status_codes.py` | Pemetaan kode status HTTP (`codes`). |
| `structures.py` | Struktur data (mis. `CaseInsensitiveDict`). |
| `utils.py` | Fungsi utilitas yang juga berguna untuk pemakaian eksternal. |
| `certs.py` | Mengembalikan CA bundle bawaan dari `certifi`. |
| `compat.py` | Lapisan kompatibilitas; dipertahankan demi kompatibilitas mundur. |
| `help.py` | Pembantu untuk laporan bug. |
| `_types.py` | Type alias internal (bukan bagian API publik). |
| `_internal_utils.py` | Utilitas internal. |
| `__version__.py` | Sumber versi paket (dibaca secara dinamis oleh `pyproject.toml`). |
| `packages.py` | Tidak dapat dipastikan dari kode sumber. |
| `py.typed` | Penanda dukungan type hints (PEP 561). |

Struktur lain di repositori:

```
├── ext/                  # Aset (logo) dan LICENSE aset
├── src/requests/         # Kode sumber paket
├── AUTHORS.rst
├── HISTORY.md            # Riwayat rilis
├── LICENSE
├── NOTICE
├── MANIFEST.in
├── Makefile
├── pyproject.toml
├── requirements-dev.txt
├── setup.py
└── tox.ini
```

## Metadata Paket

| Kunci | Nilai |
| --- | --- |
| Nama | `requests` |
| Deskripsi | Python HTTP for Humans. |
| Versi | Dinamis, dibaca dari `requests.__version__.__version__`. Nilai pastinya tidak dapat dipastikan dari materi yang diberikan; entri rilis terbaru pada `HISTORY.md` adalah **2.34.2 (2026-05-14)**. |
| Python | `>=3.10` |
| Lisensi | Apache-2.0 |
| Build backend | `setuptools.build_meta` (`setuptools>=61.0`) |
| Status pengembangan | 5 - Production/Stable |
| Topik | Internet :: WWW/HTTP; Software Development :: Libraries |
| Dokumentasi | <https://requests.readthedocs.io> |
| Source | <https://github.com/psf/requests> |

## Pengembangan dan Kontribusi

Tidak ada berkas panduan kontribusi khusus (mis. `CONTRIBUTING`) dalam materi yang diberikan. Petunjuk berikut diambil dari `Makefile`, `tox.ini`, `requirements-dev.txt`, dan `pyproject.toml`.

### Menyiapkan lingkungan

```bash
make init
# setara dengan: python -m pip install -r requirements-dev.txt
```

### Menjalankan test

```bash
make test
# setara dengan: python -m pytest tests

# Dengan laporan coverage
make coverage
```

Untuk menguji lintas versi Python dengan tox (`py310` sampai `py314`, varian `default` dan `use_chardet_on_py3`):

```bash
tox
```

Dependensi pengujian mencakup `pytest`, `pytest-cov`, `pytest-httpbin==2.1.0`, `httpbin~=0.10.0`, dan `trustme`.

### Gaya kode dan pengecekan tipe

- **Ruff** dikonfigurasi di `pyproject.toml` (target `py310`; aturan `E`, `W`, `F`, `I`, `UP`, `T10`; format kompatibel dengan black, kutip ganda).
- **Pyright** dikonfigurasi dengan `typeCheckingMode = "strict"` untuk `src/requests`.
- **Pytest** dijalankan dengan `--doctest-modules`.

### Membangun dokumentasi dan rilis

```bash
make docs      # membangun dokumentasi (cd docs && make html)
make publish   # build dan upload ke PyPI dengan twine (untuk pemelihara)
```

> Direktori `tests/` dan `docs/` dirujuk oleh konfigurasi, tetapi tidak muncul pada struktur folder yang diberikan.

## Lisensi

Didistribusikan di bawah **Apache License 2.0**. Lihat berkas [`LICENSE`](LICENSE) dan [`NOTICE`](NOTICE).

```
Requests
Copyright 2019 Kenneth Reitz
```

Direktori `ext/` memiliki berkas `LICENSE` tersendiri (Copyright 2019 Kenneth Reitz).

## Penulis dan Pemelihara

Requests dibuat oleh **Kenneth Reitz** (<me@kennethreitz.org>).

**Pemelihara saat ini** (menurut `pyproject.toml` dan `AUTHORS.rst`):

- Ian Stapleton Cordasco, [@sigmavirus24](https://github.com/sigmavirus24) (<graffatcolmingov@gmail.com>)
- Nate Prewitt, [@nateprewitt](https://github.com/nateprewitt) (<nate.prewitt@gmail.com>)

**Pemelihara sebelumnya**: Kenneth Reitz, Cory Benfield, dan Seth M. Larson.

Daftar lengkap kontributor tersedia di [`AUTHORS.rst`](AUTHORS.rst). Riwayat perubahan ada di [`HISTORY.md`](HISTORY.md).