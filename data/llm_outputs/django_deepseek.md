# Django

Django adalah sebuah framework web Python tingkat tinggi yang mendorong pengembangan cepat dan desain yang bersih serta pragmatis.

## Deskripsi

Berdasarkan metadata paket pada `pyproject.toml`, Django didefinisikan sebagai:

> "A high-level Python web framework that encourages rapid development and clean, pragmatic design."

Repositori ini merupakan sumber dari paket `Django` yang dipublikasikan melalui PyPI. Versi yang tercantum pada `django/__init__.py` adalah `6.2.0a0` (status alpha), dengan status pengembangan `Development Status :: 2 - Pre-Alpha` pada klasifikasi paket.

## Instalasi

### Prasyarat

- Python 3.12 atau lebih tinggi (`requires-python = ">= 3.12"` pada `pyproject.toml`, dan disebutkan juga pada berkas `INSTALL`).
- Build system menggunakan `setuptools>=83` dengan backend `setuptools.build_meta`.

### Perintah instalasi

Dari berkas `INSTALL`:

```
python -m pip install .
```

Perintah tersebut dijalankan dari direktori proyek. Untuk instruksi lebih rinci, `INSTALL` merujuk ke `docs/intro/install.txt` (berkas dokumentasi tidak disertakan dalam materi yang diberikan).

## Penggunaan

### Entry point CLI

`pyproject.toml` mendefinisikan dua skrip konsol:

- `django` → `django.core.management:execute_from_command_line`
- `django-admin` → `django.core.management:execute_from_command_line`

Modul juga dapat dijalankan sebagai skrip (berdasarkan `django/__main__.py`):

```
python -m django check
```

Contoh di atas diambil langsung dari docstring `django/__main__.py` yang menyebutkan `python -m django check`.

### Contoh penggunaan API

Dari `django/shortcuts.py`, tersedia fungsi bantuan seperti `render`, `redirect`, `get_object_or_404`, `get_list_or_404`, `resolve_url`, beserta varian async-nya (`aget_object_or_404`, `aget_list_or_404`).

Contoh pemakaian `redirect` (berdasarkan docstring fungsi):

- Melewatkan sebuah model → memanggil `get_absolute_url()` model tersebut.
- Melewatkan nama view (opsional dengan argumen) → menggunakan `urls.reverse()`.
- Melewatkan URL → digunakan apa adanya.
- Redirect bersifat sementara secara default; set `permanent=True` untuk redirect permanen; `preserve_request=True` untuk meminta user agent mempertahankan metode dan body HTTP asli.

Dari `django/urls/conf.py`, tersedia `path` dan `re_path` (masing-masing merupakan `partial` dari `_path` dengan `RoutePattern` dan `RegexPattern`), serta `include`.

Dari `django/urls/base.py`, tersedia `reverse`, `reverse_lazy`, `resolve`, `set_script_prefix`, `get_script_prefix`, `clear_script_prefix`, `set_urlconf`, `get_urlconf`, `is_valid_path`, `translate_url`, dan `clear_url_caches`.

### Konfigurasi aplikasi

`django/setup()` pada `django/__init__.py` mengonfigurasi settings, logging (`configure_logging`), script prefix (jika `set_prefix=True`), dan mengisi app registry melalui `apps.populate(settings.INSTALLED_APPS)`.

## Fitur utama

Fitur berikut dapat dipastikan dari struktur folder dan kode sumber yang diberikan:

- **Aplikasi bawaan (`django.contrib`)**: `admin`, `admindocs`, `auth`, `contenttypes`, `flatpages`, `gis`, `humanize`, `messages`, `postgres`, `redirects`, `sessions`, `sitemaps`, `sites`, `staticfiles`, `syndication`.
- **Lapisan HTTP**: modul `django/http` (`request.py`, `response.py`, `cookie.py`, `multipartparser.py`).
- **Middleware**: `cache`, `clickjacking`, `common`, `csp`, `csrf`, `gzip`, `http`, `locale`, `security` (berdasarkan `django/middleware/`).
- **Forms**: `boundfield`, `fields`, `forms`, `formsets`, `models`, `renderers`, `utils`, `widgets`, termasuk dukungan template Jinja2 (folder `django/forms/jinja2`).
- **Template engine**: backends, loaders, context processors, default filters/tags, engine, library, response.
- **URL resolver**: `base`, `conf`, `converters`, `exceptions`, `resolvers`, `utils`.
- **Database layer**: `backends`, `migrations`, `models`, `transaction`, `utils`.
- **Task framework**: modul `django/tasks` dengan `base.py`, `backends`, `checks`, `exceptions`, `signals`. Pada `base.py` tersedia dekorator `@task`, kelas `Task`, `TaskResult`, `TaskResultStatus`, `TaskError`, `TaskContext`, serta dukungan prioritas (`DEFAULT_TASK_PRIORITY`, `TASK_MIN_PRIORITY=-100`, `TASK_MAX_PRIORITY=100`), queue (`DEFAULT_TASK_QUEUE_NAME="default"`), dan `run_after`.
- **Dukungan ASGI dan WSGI**: `django/core/asgi.py` (`get_asgi_application`) dan `django/core/wsgi.py` (`get_wsgi_application`).
- **Content Security Policy (CSP)**: modul `django/utils/csp.py` dengan enum `CSP`, `LazyNonce`, `generate_nonce`, `build_policy`, `nonce_attr`, serta middleware `django/middleware/csp.py`.
- **Logging**: `django/utils/log.py` dengan `DEFAULT_LOGGING`, `configure_logging`, `AdminEmailHandler`, `ServerFormatter`, `log_message`, `log_response`.
- **Utilitas**: banyak modul pada `django/utils` (cache, crypto, datastructures, dateformat, dateparse, deconstruct, decorators, deprecation, duration, encoding, feedgenerator, formats, functional, hashable, html, http, inspect, ipv6, json, log, lorem_ipsum, module_loading, numberformat, regex_helper, safestring, termcolors, text, timesince, timezone, tree, version, warnings, xmlutils, `_os`, archive, asyncio, autoreload, choices, connection, copy).
- **i18n/l10n**: `django/conf/locale`, konfigurasi Transifex pada `.tx/config`, serta `django/templatetags/i18n.py` dan `l10n.py`.
- **Pengujian JavaScript**: `js_tests/` dengan QUnit (`tests.html`), dijalankan via Grunt (`Gruntfile.js`, `package.json`).

## Prasyarat

- **Runtime Python**: `>= 3.12` (dari `pyproject.toml` dan `INSTALL`). Klasifikasi mendukung Python 3.12, 3.13, 3.14, 3.15, serta `Free Threading :: 2 - Beta`.
- **Dependensi runtime** (dari `pyproject.toml`):
  - `asgiref>=3.13`
  - `sqlparse>=0.5.0`
  - `tzdata` (khusus `sys_platform == 'win32'`)
- **Dependensi opsional** (dari `[project.optional-dependencies]`):
  - `argon2 = ["argon2-cffi>=23.1.0"]`
  - `bcrypt = ["bcrypt>=4.1.1"]`
- **Node.js/npm untuk pengujian JavaScript** (dari `package.json`): `npm >= 1.3.0`.

## Pengujian

### Pengujian Python

Berkas `tox.ini` mendefinisikan environment berikut (minversion 4.0, `skipsdist = true`):

- `py3` (default python3), varian free-threaded `py315t`.
- Lint/format: `black`, `blacken-docs`, `flake8` (`>= 7.3.0`), `isort` (`>= 8.0.1`), `zizmor` (`>= 1.25.2`).
- Dokumentasi: `docs` (Sphinx, pyenchant, sphinxcontrib-spelling), `lint-docs` (sphinx-lint).
- `javascript` (menjalankan `npm install` dan `npm test`).

Perintah uji utama pada `[testenv]`:

```
{envpython} runtests.py {posargs}
```

dijalankan dengan `changedir = tests`, `usedevelop = true`, dan dependensi dari `tests/requirements/py3.txt` (atau `py3-free-threading.txt`, serta opsi `postgres`, `mysql`, `oracle`).

### Pengujian JavaScript

Dari `package.json`:

- `npm test` → `grunt test --verbose`
- `npm run biome` → `biome check`

`Gruntfile.js` mendaftarkan task `test` (`qunit` terhadap `js_tests/tests.html`) dan task `default` (`test`).

## Panduan kontribusi

Dari `CONTRIBUTING.rst`:

- Django menerima kontribusi dalam berbagai bentuk: patch kode, perbaikan dokumentasi, laporan bug, dan review patch.
- Panduan kontribusi lengkap tersedia di repositori pada `docs/internals/contributing/`, atau daring di `https://docs.djangoproject.com/en/dev/internals/contributing/`.
- Peringatan: pull request non-trivial (apa pun yang lebih dari sekadar memperbaiki typo) tanpa tiket Trac akan ditutup. Silakan buat tiket di `https://code.djangoproject.com/newticket`.
- Django menggunakan Trac untuk melacak bug, permintaan fitur, dan patch terkait karena GitHub dinilai tidak menyediakan perkakas yang memadai untuk komunitasnya. Patch dapat dikirim sebagai pull request, tetapi tanpa tiket kemungkinan besar kontribusi tidak akan diperhatikan.
- Kode Etik: `https://www.djangoproject.com/conduct/`.

## Lisensi

- Lisensi proyek: **BSD-3-Clause** (dari `pyproject.toml` dan berkas `LICENSE`).
- Berkas lisensi yang disertakan: `LICENSE`, `LICENSE.python`, `AUTHORS` (lihat `license-files` pada `pyproject.toml`).
- `LICENSE.python` menyatakan bahwa Django menyertakan kode dari Python standard library yang dilisensikan di bawah Python license, dengan teks lengkap PSF License v2, BeOpen.com, CNRI, CWI, dan Zero-Clause BSD untuk kode dokumentasi Python disertakan untuk kepatuhan.

## Kontak / penulis

- Penulis paket (dari `pyproject.toml`): **Django Software Foundation** (`foundation@djangoproject.com`).
- Berkas `AUTHORS` mencantumkan daftar kontributor (dinyatakan sebagai "inevitably incomplete list of MUCH-APPRECIATED CONTRIBUTORS"), dan menyebutkan bahwa Django awalnya dibuat pada akhir 2003 di World Online, divisi web surat kabar Lawrence Journal-World di Lawrence, Kansas.

### Tautan proyek (dari `[project.urls]`)

- Homepage: https://www.djangoproject.com/
- Documentation: https://docs.djangoproject.com/
- Release notes: https://docs.djangoproject.com/en/stable/releases/
- Funding: https://www.djangoproject.com/fundraising/
- Source: https://github.com/django/django
- Tracker: https://code.djangoproject.com/

## Badges

Tidak dapat dipastikan dari kode sumber. Tidak ada badge yang tercantum dalam materi yang diberikan.

## Metadata paket

Dari `pyproject.toml`:

| Field | Nilai |
| --- | --- |
| Nama | `Django` |
| Versi | Dinamis (`django.__version__`), saat ini `6.2.0a0` berdasarkan `django/__init__.py` |
| Requires-Python | `>= 3.12` |
| Lisensi | `BSD-3-Clause` |
| Build backend | `setuptools.build_meta` (requires `setuptools>=83`) |
| Dependensi | `asgiref>=3.13`, `sqlparse>=0.5.0`, `tzdata` (Windows) |
| Ekstra opsional | `argon2`, `bcrypt` |
| Script konsol | `django`, `django-admin` |

Dari `package.json` (pengujian JavaScript):

| Field | Nilai |
| --- | --- |
| Nama | `Django` (`private: true`) |
| Scripts | `test`: `grunt test --verbose`; `biome`: `biome check` |
| Engines npm | `>=1.3.0` |
| Dev dependencies | `@biomejs/biome` `2.4.15`, `grunt` `^1.6.2`, `grunt-cli` `^1.5.0`, `grunt-contrib-qunit` `^10.2.0`, `qunit` `^2.25.0` |

## Arsitektur

Struktur folder tingkat atas pada materi:

- `django/` — paket inti:
  - `apps/` (config, registry)
  - `conf/` (template app/project, locale, urls, `global_settings.py`)
  - `contrib/` (aplikasi bawaan: admin, admindocs, auth, contenttypes, flatpages, gis, humanize, messages, postgres, redirects, sessions, sitemaps, sites, staticfiles, syndication)
  - `core/` (cache, checks, files, handlers, mail, management, serializers, servers, `asgi.py`, `wsgi.py`, `exceptions.py`, `paginator.py`, `signals.py`, `signing.py`, `validators.py`)
  - `db/` (backends, migrations, models, `transaction.py`, `utils.py`)
  - `dispatch/` (dispatcher)
  - `forms/` (fields, forms, formsets, models, renderers, utils, widgets, template Jinja2)
  - `http/` (cookie, multipartparser, request, response)
  - `middleware/` (cache, clickjacking, common, csp, csrf, gzip, http, locale, security)
  - `tasks/` (backends, `base.py`, `checks.py`, `exceptions.py`, `signals.py`)
  - `template/` (backends, loaders, autoreload, base, context, context_processors, defaultfilters, defaulttags, engine, exceptions, library, loader, loader_tags, response, smartif, utils)
  - `templatetags/` (cache, i18n, l10n, static, tz)
  - `urls/` (base, conf, converters, exceptions, resolvers, utils)
  - `utils/` (banyak modul utilitas, termasuk `translation/`)
  - `views/` (decorators, generic, templates, csrf, debug, defaults, i18n, static)
  - `__init__.py`, `__main__.py`, `shortcuts.py`
- `extras/` — berisi `django_bash_completion`.
- `js_tests/` — pengujian JavaScript untuk admin dan gis (QUnit), plus `tests.html`.
- `scripts/` — perkakas rilis dan PR: `pr_limit/`, `pr_quality/`, `archive_eol_stable_branches.py`, `backport.sh`, `check_migrations.py`, `do_django_release.py`, `github.py`, `manage_translations.py`, `prepare_commit_msg.py`, `tests.py`, `verify_release.sh`.
- Berkas konfigurasi tingkat atas: `.tx/config` (Transifex), `biome.json` (Biome untuk JS/CSS), `Gruntfile.js`, `MANIFEST.in`, `pyproject.toml`, `tox.ini`, `zizmor.yml` (konfigurasi zizmor untuk GitHub Actions), serta berkas legal `AUTHORS`, `LICENSE`, `LICENSE.python`, `CONTRIBUTING.rst`, `INSTALL`.

Pemisahan ini mencerminkan arsitektur berlapis: lapisan HTTP (`http`, `middleware`, `views`, `urls`), lapisan data (`db`, `forms`), lapisan presentasi (`template`, `templatetags`), lapisan aplikasi bawaan (`contrib`), serta utilitas pendukung (`utils`, `dispatch`, `tasks`, `core`).