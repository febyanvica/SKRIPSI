# memU

> Personal memory as files — fast retrieval, higher accuracy, lower cost.

## Deskripsi Proyek
memU adalah sistem memori pribadi yang dirancang untuk agen AI, yang berfungsi menyimpan dan menggunakan kembali informasi penting dari alur kerja Anda. Sistem ini beroperasi dengan prinsip "memori sebagai file", menyediakan pengambilan (retrieval) yang cepat, akurasi yang lebih tinggi, dan biaya yang lebih rendah. 

memU mengintegrasikan agen host melalui dua mekanisme utama:
1. **Record**: Menyimpan informasi sesi ke dalam memori yang tahan lama.
2. **Inject**: Mengambil memori yang relevan sebelum agen memberikan jawaban.

## Fitur Utama
- **Memori Berbasis File**: Sistem file memori markdown dan workspace memorization yang terstruktur.
- **Pengambilan Cepat (Fast Retrieval)**: Mekanisme *embedding-only* tanpa panggilan LLM/chat di dalam layanan inti, memastikan kecepatan dan efisiensi biaya.
- **Penyimpanan yang Dapat Diganti (Pluggable Storage)**: Mendukung backend `inmemory`, `sqlite`, dan `postgres`.
- **Dukungan Multi-Host**: Adapter bawaan untuk berbagai agen AI, termasuk Codex, Claude Code, Cursor, OpenClaw, Hermes, WorkBuddy, dan pi.
- **Ingest Dokumen Kaya**: Kemampuan untuk memproses dokumen PDF, Office, dan HTML melalui MarkItDown.
- **Pencarian Vektor Agnostik**: Peringkat kesamaan kosinus (*cosine similarity ranking*) yang independen dari backend penyimpanan.

## Prasyarat
- Python >= 3.11 (Mendukung Python 3.11, 3.12, dan 3.13)
- Node.js >= 18 (Opsional, untuk peluncur npm `memu-cli`)
- `uv` (Sangat disarankan untuk manajemen paket dan lingkungan pengembangan)

## Instalasi

### Instalasi Produksi (PyPI)
```bash
pip install --upgrade memu-cli
```
*Catatan: Selalu gunakan flag `--upgrade` untuk memastikan Anda mendapatkan subperintah terbaru dan menghindari error `invalid choice` pada versi lama.*

### Instalasi Pengembangan
```bash
git clone https://github.com/NevaMind-AI/MemU.git
cd MemU
make install  # Membuat virtual environment dan menginstal dependensi menggunakan uv
```

## Cara Penggunaan

### Perintah CLI Utama (`memu`)
```bash
# Mengambil konteks memori berdasarkan pertanyaan bahasa alami (LLM-free, cepat)
memu retrieve "Apa preferensi peluncuran pengguna ini?"

# Menampilkan semua file recall di seluruh trek memori dan skill
memu list-files

# Menyimpan file recall dan resource yang telah disiapkan dari payload JSON
memu commit results.json

# Menyiapkan job self-evolve dari 1-10 sesi percakapan (JSON)
memu memorize prepare session.json

# Meng-commit run self-evolve yang telah disiapkan dan menghapus direktorinya
memu memorize commit <run-id>

# Membatalkan run yang telah disiapkan tanpa meng-commit
memu memorize discard <run-id>
```

### Integrasi dengan Agen Host
Setiap agen host memiliki biner adapter sendiri yang membawa panduan instalasinya masing-masing. Ganti `<your-binary>` dengan adapter yang sesuai (misalnya: `memu-codex`, `memu-claude-code`, `memu-cursor`, `memu-openclaw`, `memu-hermes`, `memu-workbuddy`, atau `memu-pi`).

```bash
# 1. Inisialisasi konfigurasi (tambahkan --cloud-api-key <key> jika menggunakan cloud)
<your-binary> init

# 2. Mencetak dan mengikuti panduan instalasi spesifik host
<your-binary> docs install

# 3. Untuk menghapus instalasi
<your-binary> docs uninstall
```

## Arsitektur
Berdasarkan struktur kode sumber, arsitektur memU terdiri dari lapisan-lapisan berikut:
- **Layanan Inti**: `MemoryService` (`src/memu/app/service.py`) sebagai akar komposisi untuk konfigurasi, penyimpanan, dan kumpulan klien embedding.
- **Penyimpanan**: Protokol dan pabrik di `src/memu/database/` dengan implementasi backend yang konsisten untuk `inmemory`, `sqlite`, dan `postgres`.
- **Embedding & Vektor**: Klien embedding di `src/memu/embedding/` dan matematika vektor/peringkat di `src/memu/vector.py`.
- **Antarmuka Baris Perintah (CLI)**: `src/memu/cli.py` dan konfigurasi lingkungan bersama (`MEMU_*`) di `src/memu/env.py`.
- **Adapter Host**: Biner jembatan untuk agen desktop di `src/memu/hosts/`.

## Panduan Kontribusi
Kami menyambut semua jenis kontribusi (laporan bug, permintaan fitur, dokumentasi, kode, pengujian). Berikut adalah langkah cepat untuk memulai:
1. Pastikan prasyarat (`uv`, Python 3.11+) terinstal.
2. Jalankan `make install` untuk menyiapkan lingkungan pengembangan dan pre-commit hooks.
3. Jalankan `make test` untuk menjalankan pengujian dengan `pytest` dan pelaporan cakupan kode.
4. Jalankan `make check` untuk pemeriksaan kualitas kode lengkap (konsistensi lock file, pre-commit, mypy, deptry).

**Standar Kode**:
- Ikuti pedoman gaya **PEP 8**.
- Gunakan **Ruff** untuk pemformatan dan linting (panjang baris: 120).
- Sertakan **type hints** untuk semua fungsi dan metode.
- Tulis **docstring** untuk API publik.
- Pertahankan cakupan pengujian (**test coverage**) > 80%.

## Metadata Paket
- **Nama Paket**: `memu-cli` (PyPI), `memu-cli` (npm)
- **Versi**: 0.11.0-beta.3 (PyPI), 0.2.0 (npm)
- **Dependensi Utama**: `httpx`, `numpy`, `openai`, `pydantic`, `sqlmodel`, `alembic`, `pendulum`, `tomlkit`, `filelock`.
- **Dependensi Opsional**: `postgres` (`pgvector`, `sqlalchemy[postgresql-psycopgbinary]`).
- **Build System**: `hatchling`

## Lisensi
Proyek ini dilisensikan di bawah **Apache License 2.0**. Lihat file `LICENSE.txt` untuk detail selengkapnya mengenai syarat dan ketentuan penggunaan.

## Kontak
- **Penulis**: MemU Team
- **Email**: contact@nevamind.ai
- **Homepage**: https://github.com/NevaMind-AI/MemU
- **Pelacak Bug**: https://github.com/NevaMind-AI/MemU/issues
- **Dokumentasi**: https://github.com/NevaMind-AI/MemU#readme