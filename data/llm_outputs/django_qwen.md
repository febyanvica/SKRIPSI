# Django

Django adalah framework web Python tingkat tinggi yang mendorong pengembangan cepat dan desain yang pragmatis serta bersih.

## Metadata Paket

- **Nama**: Django
- **Versi**: 6.2.0-alpha (Dinamis, diambil dari `django.__version__`)
- **Ekosistem**: PyPI
- **Lisensi**: BSD-3-Clause
- **Penulis**: Django Software Foundation (`foundation@djangoproject.com`)
- **Homepage**: [https://www.djangoproject.com/](https://www.djangoproject.com/)
- **Dokumentasi**: [https://docs.djangoproject.com/](https://docs.djangoproject.com/)
- **Sumber Kode**: [https://github.com/django/django](https://github.com/django/django)
- **Pelacak Bug**: [https://code.djangoproject.com/](https://code.djangoproject.com/)

## Prasyarat

- **Python**: `>= 3.12`
- **Versi Python yang Didukung**: 3.12, 3.13, 3.14, 3.15, dan Free Threading (Beta)
- **Sistem Operasi**: Independen terhadap sistem operasi (OS Independent)

## Instalasi

Pastikan Anda telah menginstal Python 3.12 atau yang lebih baru. Kemudian, jalankan perintah berikut dari command prompt di dalam direktori repositori:

```bash
python -m pip install .
```

### Dependensi

**Dependensi Utama**:
- `asgiref>=3.13`
- `sqlparse>=0.5.0`
- `tzdata` (Hanya diinstal pada platform Windows: `sys_platform == 'win32'`)

**Dependensi Opsional**:
- `argon2`: `argon2-cffi>=23.1.0`
- `bcrypt`: `bcrypt>=4.1.1`

## Cara Penggunaan

### CLI (Command Line Interface)

Django menyediakan perintah CLI melalui `django` atau `django-admin`. Anda juga dapat menjalankan modul Django langsung sebagai skrip Python:

```bash
python -m django check
```

### Integrasi WSGI / ASGI

Untuk menjalankan aplikasi Django di server produksi, gunakan aplikasi WSGI atau ASGI:

**WSGI**:
```python
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

**ASGI**:
```python
from django.core.asgi import get_asgi_application
application = get_asgi_application()
```

### Inisialisasi Aplikasi

Untuk mengonfigurasi pengaturan, logging, dan mengisi registri aplikasi secara manual:

```python
import django
django.setup()
```

## Fitur Utama

Berdasarkan struktur modul dan paket kontribusinya, Django menyediakan:

- **ORM & Migrasi Database**: Sistem pemetaan objek-relasional dan manajemen migrasi skema (`django.db`).
- **Antarmuka Admin**: Panel administrasi otomatis yang dapat disesuaikan (`django.contrib.admin`).
- **Autentikasi & Otorisasi**: Sistem autentikasi dan manajemen pengguna bawaan (`django.contrib.auth`).
- **Routing URL**: Sistem routing URL yang fleksibel dengan dukungan namespace dan path converters (`django.urls`).
- **Template Engine**: Sistem templating dengan filter, tag bawaan, dan dukungan Jinja2 (`django.template`, `django.templatetags`).
- **Formulir & Validasi**: Penanganan formulir, widget, dan validasi data (`django.forms`).
- **Middleware**: Pemrosesan permintaan/respons global seperti CSRF, CSP, GZip, dan Keamanan (`django.middleware`).
- **Sistem Task**: Abstraksi backend untuk antrian task asinkron/sinkron (`django.tasks`).
- **Dukungan Asinkron**: Dukungan penuh untuk WSGI dan ASGI 3.
- **Content Security Policy (CSP)**: Utilitas untuk membangun dan mengelola header CSP dengan nonce yang aman (`django.utils.csp`).
- **Dukungan GIS**: Sistem Informasi Geografis dan widget peta (`django.contrib.gis`).
- **Internasionalisasi (i18n)**: Dukungan terjemahan, lokalisasi, dan zona waktu (`django.utils.translation`).
- **Shortcuts & Views**: Fungsi pembantu lintas MVC seperti `render`, `redirect`, `get_object_or_404` (`django.shortcuts`).

## Arsitektur Proyek

Struktur folder utama dari framework ini mencerminkan pemisahan tugas yang jelas:

- `django/apps/`: Registri dan konfigurasi aplikasi.
- `django/conf/`: Pengaturan global, templat proyek, dan konfigurasi locale.
- `django/contrib/`: Aplikasi opsional bawaan (admin, auth, gis, sessions, staticfiles, dll.).
- `django/core/`: Utilitas inti (cache, mail, management commands, handler WSGI/ASGI).
- `django/db/`: Backend database, model, dan migrasi.
- `django/forms/`: Penanganan formulir dan rendering.
- `django/http/`: Objek request dan response.
- `django/middleware/`: Hook pemrosesan request/response.
- `django/tasks/`: Abstraksi backend task queue.
- `django/template/`: Engine template dan loader.
- `django/urls/`: Routing dan resolusi URL.
- `django/utils/`: Berbagai utilitas pembantu (kriptografi, encoding, timezone, CSP, dll.).
- `django/views/`: Decorator, generic views, dan defaults.

## Panduan Kontribusi

Django menyambut kontribusi berupa patch kode, perbaikan dokumentasi, laporan bug, dan ulasan patch.

- **Pedoman Lengkap**: Tersedia di `docs/internals/contributing/` atau secara online di [Django Contributing Guide](https://docs.djangoproject.com/en/dev/internals/contributing/).
- **Pelacakan Bug**: Django menggunakan Trac. **Peringatan**: Pull request yang tidak sepele (lebih dari sekadar perbaikan typo) tanpa tiket Trac akan ditutup! Silakan ajukan tiket di [code.djangoproject.com/newticket](https://code.djangoproject.com/newticket) sebelum menyarankan perubahan.
- **Kode Etik**: Harap baca dan ikuti [Kode Etik Django](https://www.djangoproject.com/conduct/) untuk menjaga komunitas tetap terbuka dan inklusif.

## Lisensi

Django dilisensikan di bawah **BSD 3-Clause License**.
Hak Cipta (c) Django Software Foundation dan kontributor individu.

Beberapa bagian dari pustaka standar Python disertakan dalam proyek ini, yang dilisensikan di bawah **Python Software Foundation License Version 2**. Lihat file `LICENSE` dan `LICENSE.python` untuk detail lengkap mengenai syarat dan ketentuan.

## Penulis & Sejarah

Django pada awalnya dibuat pada akhir tahun 2003 di World Online, divisi web dari surat kabar Lawrence Journal-World di Lawrence, Kansas.

Proyek ini dikelola oleh **Django Software Foundation** dan dikembangkan oleh banyak kontributor yang terdaftar dalam file `AUTHORS`.