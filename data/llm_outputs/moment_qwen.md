# Moment.js

> **Catatan:** Moment.js berada dalam mode pemeliharaan (maintenance mode). Untuk informasi lebih lanjut, kunjungi https://momentjs.com/news/

## Deskripsi Proyek
Moment.js adalah pustaka JavaScript bebas dependensi (dependency-free) untuk mengurai (parse), memvalidasi, memanipulasi, dan menampilkan tanggal dan waktu. Pustaka ini menyediakan API yang luas dengan dukungan lokalisasi (i18n/l10n) untuk banyak bahasa serta riwayat kompatibilitas yang panjang.

## Metadata Paket
- **Nama**: moment
- **Versi**: 2.31.0
- **Lisensi**: MIT
- **Homepage**: https://momentjs.com
- **Repository**: github:moment/moment
- **Issues**: https://github.com/moment/moment/issues
- **Kata Kunci**: moment, date, time, i18n, l10n

## Prasyarat & Lingkungan
### Runtime
- **Node.js**: `*` (Semua versi)
- **Browser**: Mendukung CommonJS, AMD, dan global browser (UMD).

### Pengembangan (Development)
- **Node.js**: `^22.22.2 || ^24.15.0 || >=26.0.0`
- **Package Manager**: `pnpm@11.22.0`
- **TypeScript**: Mendukung pengujian dari TypeScript 1.8 hingga 7.x.

## Instalasi
Untuk mengatur dependensi pengembangan repositori ini:
```bash
pnpm install
```

## Cara Penggunaan
Moment.js dapat digunakan di berbagai lingkungan (Node.js, Browser, AMD).

### Dasar (TypeScript / JavaScript)
```javascript
// Mengimpor moment
var moment = require('moment'); // CommonJS

// Membuat objek moment
var now = moment();
var date = moment('2026-12-08');
var strictDate = moment('2026-12-08', 'YYYY-MM-DD', true); // Strict parsing

// Manipulasi dan Format
date.add(1, 'day');
date.format('LLLL'); // Output tergantung locale

// Durasi
var duration = moment.duration({ hours: 2, minutes: 30 });
duration.humanize();
```

### Lokalisasi (Locale)
Moment mendukung banyak locale yang terletak di direktori `locale/`.
```javascript
// Mendefinisikan atau memuat locale (contoh dari locale/af.js)
moment.defineLocale('af', {
    months: 'Januarie_Februarie_Maart_...'.split('_'),
    // ... konfigurasi locale lainnya
});
moment.locale('af');
```

## Fitur Utama
- **Parsing & Validasi**: Mendukung parsing ketat (strict parsing) dan format bawaan seperti ISO 8601 dan RFC 2822.
- **Manipulasi Tanggal**: Menambah, mengurangi, dan mengubah komponen tanggal/waktu.
- **Durasi**: Membuat dan memanipulasi durasi waktu, termasuk validitas durasi.
- **Waktu Relatif & Kalender**: Menampilkan waktu dalam format relatif (misal: "2 hours ago") atau format kalender.
- **Internasionalisasi (i18n)**: Katalog locale yang sangat besar untuk format tanggal, nama bulan/hari, dan waktu relatif.
- **TypeScript Support**: Deklarasi tipe data bawaan (`moment.d.ts`) yang kompatibel dengan TypeScript 1.x hingga 7.x.
- **Tanpa Dependensi Runtime**: Pustaka ini tidak memiliki dependensi runtime.

## Arsitektur Proyek
Berdasarkan struktur folder, proyek ini dibagi menjadi beberapa bagian utama:
- `src/lib/`: Kode implementasi inti (create, duration, format, locale, moment, parse, units, utils).
- `src/locale/`: Definisi sumber untuk semua locale yang didukung.
- `moment.js` & `locale/`: Artefak rilis yang di-generate (CommonJS/UMD).
- `min/`: Versi minified dari pustaka dan locale.
- `ts3.1-typings/` & `moment.d.ts`: Deklarasi tipe TypeScript.
- `typing-tests/`: Pengujian kompatibilitas tipe data untuk berbagai versi TypeScript.
- `scripts/`: Skrip untuk build, testing, benchmark, dan rilis.
- `meteor/`: Integrasi untuk framework Meteor.

*Catatan: File seperti `moment.js`, `locale/`, `dist/`, dan `min/` adalah artefak rilis yang di-generate. Jangan diedit secara manual.*

## Panduan Kontribusi & Pengembangan
### Perintah Script (PNPM)
- `pnpm test`: Menjalankan seluruh test.
- `pnpm test -- --only=<test>`: Menjalankan test secara spesifik.
- `pnpm validate`: Menjalankan linting dan test sebelum commit.
- `pnpm build`: Membangun artefak distribusi.
- `pnpm lint`: Menjalankan ESLint dan Markdownlint.
- `pnpm benchmark`: Menjalankan benchmark performa.

### Konvensi Kode
- Kode sumber dan test di-lint sebagai ES2015.
- Menggunakan pola berorientasi kompatibilitas seperti `var` dan aturan `one-var`.
- Skrip dapat menggunakan sintaks Node.js modern.
- **Jangan menambah dependensi runtime** tanpa keputusan desain yang eksplisit.
- Perubahan pada locale memerlukan test khusus locale dan tinjauan berbasis bukti.

### Pelaporan Kerentanan (Security)
Laporkan masalah keamanan secara pribadi melalui formulir **Report a vulnerability** di GitHub (tab Security). Jangan membuat issue publik untuk masalah keamanan. Jika tidak ada tanggapan dalam 6 hari kerja, eskalasi ke OpenJS Foundation CNA di `security@lists.openjsf.org`.

## Lisensi
Copyright (c) OpenJS Foundation and other contributors

Dilisensikan di bawah **MIT License**. Lihat file `LICENSE` untuk detail lebih lanjut.

## Penulis / Kontak
- **Penulis Utama**: Tim Wood, Iskren Chernev, Moment.js contributors
- **Email Kontak (Composer)**: washwithcare@gmail.com (Tim Wood)