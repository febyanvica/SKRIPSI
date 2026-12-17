# Bootstrap

[![npm version](https://img.shields.io/badge/npm-6.0.0--alpha.2-blue.svg)](https://www.npmjs.com/package/bootstrap)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

The most popular front-end framework for developing responsive, mobile first projects on the web.

## Deskripsi Proyek

Bootstrap adalah toolkit frontend yang kuat, dapat diperluas, dan kaya fitur. Bangun dan sesuaikan dengan Sass, manfaatkan sistem grid dan komponen bawaan, serta hidupkan proyek Anda dengan plugin JavaScript yang canggih.

- **Homepage:** https://getbootstrap.com/
- **Ekosistem:** NPM, Composer, Meteor

## Fitur Utama

- **Mobile-First & Responsif:** Dibangun dengan sistem grid responsif dan fitur CSS modern seperti `color-mix()`, `light-dark()`, CSS layers, dan logical properties.
- **Sistem Desain Berbasis Token:** Token komponen adalah peta SCSS dari CSS custom properties, digabungkan melalui `defaults()` dan dikeluarkan melalui `@include tokens()`.
- **Komponen Modern:** Termasuk Alert, Button, Carousel, Collapse, Combobox, Datepicker, Dialog, Drawer, Menu, NavOverflow, OtpInput, Popover, Range, ScrollSpy, Strength, Tab, Toast, Toggler, dan Tooltip.
- **Dukungan Dialog Native:** Komponen Dialog dan Drawer memanfaatkan elemen HTML `<dialog>` native.
- **Integrasi Floating UI:** Penempatan presisi untuk dropdown, tooltip, dan popover menggunakan `@floating-ui/dom`.
- **Sumber TypeScript:** Plugin JavaScript diketik secara ketat menggunakan TypeScript dan di-bundle melalui Rolldown.
- **Aksesibilitas:** Dukungan atribut ARIA yang komprehensif, focus rings, dan navigasi keyboard.

## Metadata Paket

- **Nama:** `bootstrap`
- **Versi:** `6.0.0-alpha.2`
- **Tipe Modul:** `module` (ESM)
- **Peer Dependencies:** `@floating-ui/dom` (^1.8.0), `vanilla-calendar-pro` (^3.4.2)
- **Ekspor Paket:** JS (`./js/dist/index.js`), CSS (`dist/css/bootstrap.css`), SCSS (`scss/bootstrap.scss`)

## Instalasi

### NPM
```bash
npm install bootstrap
```

### CDN
Sertakan CSS dan JS yang telah dikompilasi melalui jsDelivr:

```html
<!-- CSS -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-MKn5NWVBEuQXJE7TSKSgPUmMiSCmVTfCsR+VSSeQpHnoyJQZZFn/kBn+Ht5jZDPQ" crossorigin="anonymous">

<!-- JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/js/bootstrap.bundle.min.js" integrity="sha384-+PW0IDVGGwmpaBQvcXY+W0BcpHpITFB3dSfSoGvDdHtLbrLpSbpGcvtQRM/BJpz+" crossorigin="anonymous"></script>
```

## Prasyarat

- **Node.js & NPM:** Diperlukan untuk membangun framework dan menjalankan situs dokumentasi.
- **Sass:** Diperlukan jika mengompilasi file sumber SCSS secara manual.
- **Dukungan Browser:** Browser modern (floor browser diturunkan dari `.browserslistrc` pada waktu build).

## Cara Penggunaan

### JavaScript (ES Modules)
Impor komponen secara individual dari paket:

```javascript
import { Dialog, Drawer, Menu, Toast, Tooltip } from 'bootstrap'

// Contoh: Inisialisasi Toast
const toastEl = document.getElementById('myToast')
const toast = new Toast(toastEl, { autohide: true, delay: 5000 })
toast.show()
```

### Sass
Impor file Sass utama untuk mengompilasi CSS:

```scss
@import "bootstrap/scss/bootstrap";
```

### Perintah CLI (Pengembangan)
Untuk mengerjakan framework secara lokal:

```bash
# Mulai dev server (watch + Astro docs di port 9001)
npm start

# Build penuh CSS + JS
npm run dist

# Kompilasi, prefix, dan minify CSS
npm run css

# Kompilasi dan minify JS
npm run js

# Jalankan linter
npm run css-lint
npm run js-lint

# Bangun situs dokumentasi
npm run docs-build

# Jalankan suite tes penuh
npm test
```

## Arsitektur

- `js/src/`: Kode sumber TypeScript untuk plugin dan komponen JavaScript.
- `scss/`: File sumber Sass untuk framework CSS, diorganisir berdasarkan tokens, mixins, dan komponen.
- `site/`: Sumber situs dokumentasi berbasis Astro 5 + MDX.
- `dist/`: Output CSS dan JS yang telah dikompilasi dan diminifikasi (di-generate).
- `build/`: Skrip build (Rolldown, PostCSS, dll).

## Panduan Kontribusi

- **Gaya Penulisan:** Gunakan ASD-STE100 Simplified Technical English untuk semua prosa, dokumentasi, komentar kode, dan pesan commit.
- **Konvensi SCSS:** Hanya gunakan `@use` / `@forward` (jangan `@import`). Utamakan logical properties (contoh: `padding-inline-start`). Gunakan sistem token untuk variabel komponen.
- **Konvensi JS/TS:** Sumber TypeScript, ESM-only, tanpa semicolon, indentasi 2 spasi. Impor harus menggunakan ekstensi `.js`.
- **Validasi:** Selalu jalankan `npm run css-lint`, `npm run js-lint`, `npm run dist`, dan `npm run docs-build` sebelum melakukan perubahan.
- **Keamanan:** Untuk melaporkan masalah keamanan, kirim email ke [security@getbootstrap.com](mailto:security@getbootstrap.com) dengan kata "SECURITY" pada baris subjek.

## Lisensi

Dirilis di bawah [Lisensi MIT](LICENSE).
Hak Cipta (c) 2011-2026 The Bootstrap Authors.

## Kontak & Penulis

- **Penulis:** Mark Otto, Jacob Thornton, dan kontributor Bootstrap.
- **Repositori:** [github.com/twbs/bootstrap](https://github.com/twbs/bootstrap)
- **Laporan Bug:** [github.com/twbs/bootstrap/issues](https://github.com/twbs/bootstrap/issues)
- **Dukungan Pendanaan:** [GitHub Sponsors](https://github.com/sponsors/twbs) | [OpenCollective](https://opencollective.com/bootstrap)