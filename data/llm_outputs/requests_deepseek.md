# requests

**Python HTTP for Humans.**

Requests adalah pustaka HTTP untuk Python yang menyediakan API sederhana dan ramah pengguna untuk mengirim permintaan HTTP. Proyek ini tersedia di PyPI dengan nama paket `requests` dan berstatus Production/Stable.

---

## Deskripsi Proyek

Requests memungkinkan pengembang mengirim permintaan HTTP (GET, OPTIONS, HEAD, POST, PUT, PATCH, DELETE) melalui API tingkat tinggi. Modul `requests.api` menyediakan fungsi pembungkus (`request`, `get`, `options`, `head`, `post`, `put`, `patch`, `delete`) yang masing-masing membuat `Session` sementara, mengirim permintaan, lalu menutup sesi secara otomatis.

Selain API fungsional, Requests menyediakan objek `Session` untuk permintaan berulang, objek `Request`/`PreparedRequest` untuk persiapan permintaan secara eksplisit, serta `Response` sebagai representasi respons server.

---

## Instalasi

Paket didistribusikan melalui PyPI:

```shell
pip install requests
```

Prasyarat versi Python: **>= 3.10** (ditegakkan oleh `setup.py` yang menghentikan instalasi pada versi Python lebih lama).

Build system menggunakan `setuptools>=61.0` dengan backend `setuptools.build_meta` (PEP 517).

Ekstra opsional yang tersedia:

```shell
pip install "requests[socks]"                  # dukungan proxy SOCKS via PySocks
pip install "requests[use_chardet_on_py3]"      # gunakan chardet alih-alih charset_normalizer
```

Ekstra `security` didefinisikan tetapi berupa no-op (daftar kosong).

---

## Cara Penggunaan

### Permintaan dasar

```python
>>> import requests
>>> req = requests.request('GET', 'https://httpbin.org/get')
>>> req
<Response [200]>
```

### Fungsi pembungkus per metode

```python
import requests

r = requests.get("https://httpbin.org/get", params={"key": "value"})
r = requests.post("https://httpbin.org/post", data={"key": "value"})
r = requests.put("https://httpbin.org/put", data={"key": "value"})
r = requests.patch("https://httpbin.org/patch", data={"key": "value"})
r = requests.delete("https://httpbin.org/delete")
r = requests.head("https://httpbin.org/get")   # allow_redirects=False secara default
r = requests.options("https://httpbin.org/get")
```

### Menggunakan `Request` dan `PreparedRequest`

```python
>>> import requests
>>> req = requests.Request('GET', 'https://httpbin.org/get')
>>> req.prepare()
<PreparedRequest [GET]>

>>> s = requests.Session()
>>> s.send(req.prepare())
<Response [200]>
```

### Parameter `request()`

Berdasarkan docstring `requests.api.request`, parameter yang didukung meliputi:

- `method` — `GET`, `OPTIONS`, `HEAD`, `POST`, `PUT`, `PATCH`, atau `DELETE`
- `url` — URL tujuan
- `params` — dictionary, list of tuples, atau bytes untuk query string
- `data` — dictionary, list of tuples, bytes, atau file-like untuk body
- `json` — objek Python yang dapat diserialisasi JSON
- `headers` — dictionary header HTTP
- `cookies` — dict atau `CookieJar`
- `files` — dictionary `'name': file-like-objects` untuk multipart upload (mendukung 2-tuple, 3-tuple, dan 4-tuple)
- `auth` — tuple auth untuk Basic/Digest/Custom HTTP Auth
- `timeout` — float atau tuple `(connect timeout, read timeout)`
- `allow_redirects` — bool (default `True`)
- `proxies` — dictionary pemetaan protokol ke URL proxy
- `verify` — bool atau path ke CA bundle (default `True`)
- `stream` — jika `False`, konten respons langsung diunduh
- `cert` — path ke file sertifikat klien `.pem`, atau tuple `('cert', 'key')`

### Autentikasi

Modul `requests.auth` menyediakan:

- `HTTPBasicAuth(username, password)`
- `HTTPProxyAuth(username, password)`
- `HTTPDigestAuth(username, password)`

`HTTPDigestAuth` mendukung algoritma hashing MD5, MD5-SESS, SHA, SHA-256, dan SHA-512.

### Hooks

Modul `requests.hooks` menyediakan event hook `response`:

```python
def print_status(r, *args, **kwargs):
    print(r.status_code)

requests.get("https://httpbin.org/get", hooks={"response": print_status})
```

### Informasi bug report

Modul `requests.help` menyediakan fungsi `info()` dan entry point `main()` yang mencetak informasi lingkungan (platform, implementasi Python, versi urllib3, chardet/charset_normalizer, pyOpenSSL, cryptography, idna, dan versi Requests) sebagai JSON.

---

## Fitur Utama

Berdasarkan kode sumber dan metadata:

- API tingkat tinggi untuk metode HTTP umum (GET, OPTIONS, HEAD, POST, PUT, PATCH, DELETE)
- Manajemen sesi melalui `Session` (permintaan `with` menutup sesi dan socket)
- Dukungan Basic, Proxy, dan Digest Authentication
- Dukungan multipart/form-data melalui parameter `files`
- Dukungan query parameter, form-encoding, dan pengiriman JSON
- Dukungan proxy, termasuk ekstra opsional SOCKS (`PySocks`)
- Kontrol verifikasi TLS (`verify`) dan sertifikat klien (`cert`)
- Dukungan timeout dalam bentuk float maupun tuple
- Sistem hooks dengan event `response`
- Deteksi encoding opsional melalui `chardet` atau `charset_normalizer`
- Type hints inline (sejak 2.34.0, menggantikan typeshed) dengan file `py.typed`
- Dukungan Python 3.10 hingga 3.15, CPython dan PyPy, termasuk free-threading (3.14t)

---

## Prasyarat

- **Python**: `>=3.10` (classifier mencakup 3.10, 3.11, 3.12, 3.13, 3.14, 3.15; implementasi CPython dan PyPy; Free Threading :: 2 - Beta)
- **Dependensi runtime**:
  - `charset_normalizer>=2,<4`
  - `idna>=2.5,<4`
  - `urllib3>=1.26,<3`
  - `certifi>=2023.5.7`

---

## Panduan Kontribusi

Dari `Makefile`, `tox.ini`, dan metadata:

- Instalasi dependensi pengembangan:
  ```shell
  python -m pip install -r requirements-dev.txt
  ```
- Menjalankan tes:
  ```shell
  python -m pytest tests
  ```
- Menjalankan tes CI dengan laporan JUnit:
  ```shell
  python -m pytest tests --junitxml=report.xml
  ```
- Mengukur coverage:
  ```shell
  python -m pytest --cov-config .coveragerc --verbose --cov-report term --cov-report xml --cov=src/requests tests
  ```
- Membangun dokumentasi:
  ```shell
  cd docs && make html
  ```
- Matriks tox: `py{310,311,312,313,314}-{default, use_chardet_on_py3}`
- Pemeriksaan tipe: `pyright` dengan `typeCheckingMode = "strict"` untuk `src/requests`
- Linting/format: `ruff` (target `py310`, quote style double, indent space)

Daftar kontributor dan maintainer tercatat di `AUTHORS.rst`.

---

## Lisensi

Apache License 2.0. Lihat file `LICENSE` dan `NOTICE` (Copyright 2019 Kenneth Reitz). Metadata paket mencantumkan `license = {text = "Apache-2.0"}` dan classifier `License :: OSI Approved :: Apache Software License`.

---

## Kontak / Penulis

- **Author**: Kenneth Reitz <me@kennethreitz.org>
- **Maintainer**:
  - Ian Stapleton Cordasco <graffatcolmingov@gmail.com>
  - Nate Prewitt <nate.prewitt@gmail.com>
- **Dokumentasi**: https://requests.readthedocs.io
- **Sumber**: https://github.com/psf/requests

---

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada URL badge yang tercantum dalam materi yang diberikan).

---

## Metadata Paket

| Field | Nilai |
|---|---|
| Nama | `requests` |
| Deskripsi | Python HTTP for Humans. |
| Lisensi | Apache-2.0 |
| Requires-Python | `>=3.10` |
| Status | Development Status :: 5 - Production/Stable |
| Build backend | `setuptools.build_meta` (`setuptools>=61.0`) |
| Versi | Dinamis, diambil dari `requests.__version__.__version__` |

**Dependensi wajib**: `charset_normalizer>=2,<4`, `idna>=2.5,<4`, `urllib3>=1.26,<3`, `certifi>=2023.5.7`

**Ekstra opsional**:
- `socks`: `PySocks>=1.5.6, !=1.5.7`
- `use_chardet_on_py3`: `chardet>=3.0.2,<8`
- `security`: (kosong / no-op)

**Grup dependensi pengembangan**:
- `test`: `requests[socks]`, `pytest-httpbin==2.1.0`, `httpbin~=0.10.0`, `pytest-cov`, `pytest-mock`, `pytest-xdist`, `pytest>=3`, `trustme`
- `typecheck`: `pyright`, `typing_extensions`, `chardet`, `cryptography`, `PyOpenSSL`

---

## Arsitektur

Struktur paket menggunakan layout `src` (`src/requests/`), dengan modul-modul berikut:

| Modul | Peran (berdasarkan kode sumber) |
|---|---|
| `api.py` | API fungsional (`request`, `get`, `options`, `head`, `post`, `put`, `patch`, `delete`) |
| `sessions.py` | Implementasi `Session` |
| `models.py` | `Request`, `PreparedRequest`, `Response`, serta mixin encoding dan hooks |
| `adapters.py` | Adapter transport (mis. `HTTPAdapter`) |
| `auth.py` | Handler autentikasi (`AuthBase`, `HTTPBasicAuth`, `HTTPProxyAuth`, `HTTPDigestAuth`) |
| `cookies.py` | Utilitas cookie dan `RequestsCookieJar` |
| `hooks.py` | Sistem hooks (`response`) |
| `structures.py` | Struktur data seperti `CaseInsensitiveDict` |
| `status_codes.py` | Pemetaan kode status HTTP |
| `exceptions.py` | Hierarki exception Requests |
| `utils.py` | Utilitas umum (netrc, proxy bypass, encoding, dsb.) |
| `certs.py` | Penentuan path CA bundle default via `certifi` |
| `compat.py` | Kompatibilitas import dan deteksi library |
| `help.py` | Informasi bug report |
| `_internal_utils.py` | Utilitas internal (validasi header, dsb.) |
| `_types.py` | Alias tipe internal (bukan API publik) |
| `__version__.py` | Sumber versi dinamis |
| `py.typed` | Penanda type hints inline |

Direktori pendukung di tingkat repositori: `ext/` (aset logo dan lisensi terpisah), `tests/` (dirujuk oleh `tox.ini`, `MANIFEST.in`, dan konfigurasi pytest), serta berkas konfigurasi `pyproject.toml`, `setup.py`, `tox.ini`, `Makefile`, `MANIFEST.in`, `requirements-dev.txt`, `AUTHORS.rst`, `HISTORY.md`, `LICENSE`, dan `NOTICE`.

Konfigurasi pytest menggunakan `--doctest-modules` dengan `testpaths = ["tests"]`.

---

*Catatan: Bagian kode sumber yang tersedia hanya sebagian (beberapa file terpotong), sehingga detail implementasi tertentu (misalnya isi lengkap `sessions.py`, `adapters.py`, dan `models.py`) tidak dapat dipastikan sepenuhnya dari materi yang diberikan.*