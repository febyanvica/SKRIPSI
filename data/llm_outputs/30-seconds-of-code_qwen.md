# 30-seconds-of-code

[![Node.js Version](https://img.shields.io/badge/node-%3E%3D22.14.0-brightgreen)](https://nodejs.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Content License: CC BY 4.0](https://img.shields.io/badge/Content%20License-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)

30 seconds of code adalah situs web yang berisi kumpulan artikel dan cuplikan kode (snippets) untuk meningkatkan keterampilan pengembangan perangkat lunak. Proyek ini dibangun menggunakan Astro dan menyediakan konten yang terorganisir dalam berbagai bahasa pemrograman dan topik pengembangan web.

## Prasyarat

- Node.js `>=22.14.0` (sesuai dengan konfigurasi `engines` pada `package.json`)
- NPM (Node Package Manager)

## Instalasi

1. Kloning repositori ini:
   ```bash
   git clone https://github.com/Chalarangelo/30-seconds-of-code.git
   cd 30-seconds-of-code
   ```
2. Instal dependensi:
   ```bash
   npm install
   ```

## Cara Penggunaan

Proyek ini menyediakan berbagai skrip yang dapat dijalankan melalui NPM untuk pengembangan, pembangunan, dan pengujian:

| Perintah | Deskripsi |
|----------|-----------|
| `npm run dev` | Menjalankan server pengembangan Astro di port 8000. |
| `npm run watch` | Menjalankan server pengembangan dan memantau perubahan dengan `bin/prepare watch --fast-highlight`. |
| `npm run start` | Alias untuk `npm run dev`. |
| `npm run observe` | Menjalankan server pengembangan dan memantau perubahan. |
| `npm run build` | Membangun situs web untuk produksi menggunakan `astro build`. |
| `npm run preview` | Pratinjau build produksi di port 9000. |
| `npm run create` | Menjalankan `bin/prepare create` untuk membuat konten baru. |
| `npm run create-component` | Menjalankan `bin/prepare create-component` untuk membuat komponen baru. |
| `npm run console` | Menjalankan `bin/console`. |
| `npm run test` | Menjalankan suite pengujian menggunakan `vitest`. |

## Fitur Utama

- **Koleksi Konten Terstruktur**: Mendukung artikel dan cuplikan kode untuk JavaScript, CSS, HTML, Python, React, dan Git (berdasarkan struktur folder `content/languages` dan `content/snippets`).
- **Pemrosesan Markdown Kustom**: Dilengkapi dengan plugin AST (remark) dan HAST (rehype) untuk penyorotan kode, penyematan CodePen, transformasi heading, admonitions, dan komponen web.
- **Mesin Pencarian**: Implementasi pencarian dengan tokenisasi, filtering stop words, dan stemming (Porter Stemmer) untuk hasil yang relevan.
- **SEO & Syndication**: Pembuatan Sitemap (`sitemap.xml`) dan RSS Feed (`feed.xml`) secara otomatis.
- **Optimasi Aset**: Dukungan untuk optimasi gambar dan caching menggunakan header keamanan dan cache-control yang dikonfigurasi di `public/_headers`.

## Arsitektur Proyek

Struktur folder utama mencerminkan pemisahan yang jelas antara konten, logika bisnis, dan presentasi:

- `content/`: Berisi semua konten situs web, termasuk `snippets` (artikel/kode), `collections` (koleksi topik), `languages` (definisi bahasa), dan `assets` (gambar, ikon, ilustrasi).
- `src/`: Kode sumber aplikasi Astro.
  - `astro/`: Komponen, layout, halaman, dan skrip spesifik Astro.
  - `core/`: Kelas dasar seperti `Model` dan `RecordSet` untuk manajemen data.
  - `models/`: Definisi model data (Snippet, Collection, Language, dll.).
  - `lib/`: Utilitas seperti `feed.js`, `sitemap.js`, `searchIndex.js`, dan `contentUtils`.
  - `adapters/` & `serializers/`: Penanganan format data dan presentasi halaman.
- `public/`: Aset statis, `robots.txt`, `manifest.webmanifest`, dan file konfigurasi server (`_headers`).
- `logo/`: Sumber daya dan panduan penggunaan logo.

## Panduan Kontribusi

Proyek ini didukung oleh komunitas. Silakan berkontribusi dengan mengirimkan *Issue* atau *Pull Request* terkait bug, peningkatan, atau kesalahan ketik.

**Aturan Utama:**
1. Selalu bersikap sopan dan menghormati orang lain.
2. Untuk perubahan konten situs web, **hanya modifikasi file** di bawah direktori `content/snippets` atau `content/collections`.
3. Ikuti pedoman penulisan yang ketat, termasuk:
   - Gunakan ejaan Bahasa Inggris Amerika.
   - Tulis kalimat pendek (idealnya 20 kata atau kurang).
   - Gunakan kalimat aktif dan nada imperatif untuk dokumentasi kode.
   - Hindari jargon yang berlebihan dan pertahankan tingkat keterbacaan setara kelas 10 atau di bawahnya.

Lihat file `CONTRIBUTING.md` untuk detail lengkap pedoman penulisan, format kode, dan standar komunitas.

## Lisensi

- **Kode Sumber**: Dilisensikan di bawah [Lisensi MIT](LICENSE) (sesuai metadata `package.json`).
- **Konten**: Dilisensikan di bawah [Creative Commons Attribution 4.0 International Public License](LICENSE).

## Kontak & Penulis

- **Penulis/Pemelihara**: Angelos Chalaris ([chalarangelo](https://github.com/Chalarangelo))
- **Situs Web**: [https://www.30secondsofcode.org](https://www.30secondsofcode.org)
- **Laporan Kerentanan Keamanan**: Hubungi [chalarangelo@gmail.com](mailto:chalarangelo@gmail.com) (lihat `SECURITY.md`).
- **Issue Tracker**: [GitHub Issues](https://github.com/Chalarangelo/30-seconds-of-code/issues)

## Metadata Paket

- **Nama**: `30-seconds-of-code`
- **Versi**: `13.0.0`
- **Tipe**: `module`
- **Dependensi Pengembangan Utama**: `astro` (^6.4.6), `eslint` (^9.28.0), `prettier` (^3.5.3), `vitest` (^3.2.6), `shiki` (^3.6.0), `sass` (^1.89.2), `sharp` (^0.34.2), dan lainnya (lihat `package.json` untuk daftar lengkap).