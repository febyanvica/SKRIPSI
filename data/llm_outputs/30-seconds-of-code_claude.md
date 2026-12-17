# 30 seconds of code

![Versi](https://img.shields.io/badge/versi-13.0.0-blue)
![Node](https://img.shields.io/badge/node-%3E%3D22.14.0-brightgreen)
![Astro](https://img.shields.io/badge/dibangun%20dengan-Astro-ff5d01)

Situs web **30 seconds of code**: artikel dan cuplikan kode (*snippet*) untuk meningkatkan kemampuan pengembangan perangkat lunak. Deskripsi situs: "Coding articles to level up your development skills". Situs produksi: <https://www.30secondsofcode.org>.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur dan Struktur Folder](#arsitektur-dan-struktur-folder)
- [Metadata Paket](#metadata-paket)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Keamanan](#keamanan)
- [Lisensi](#lisensi)
- [Penulis dan Kontak](#penulis-dan-kontak)

## Fitur Utama

- **Artikel dan snippet** dalam beberapa bahasa dan topik: JavaScript, CSS, HTML, React, Python, dan Git (lihat `content/snippets` dan `content/languages`).
- **Koleksi artikel** per bahasa atau topik, termasuk `cheatsheets` dan `webdev` (lihat `content/collections` dan `content/hub.yaml`).
- **Pencarian**: indeks pencarian dibuat dengan tokenisasi teks, HTML, dan token. Prosesnya mencakup *stemming* (Porter stemmer), penyaringan *stop word*, dan penyaringan token yang tidak berguna (`src/lib/search`, `src/lib/searchIndex.js`).
- **Pemrosesan Markdown** berbasis `unified`, `remark`, dan `rehype`. Plugin yang tersedia mencakup penyorotan kode, tautan otomatis untuk kode inline, transformasi heading, admonition, pembungkus tabel, pengamanan tautan eksternal, penyematan CodePen, dan penyematan artikel (`src/lib/contentUtils/markdownParser/plugins`).
- **Feed RSS** yang memuat hingga 50 snippet terbaru (`src/lib/feed.js`).
- **Sitemap** dan **pengalihan URL** (`src/lib/sitemap.js`, `src/lib/redirects.js`, `content/redirects.yaml`).
- **Penyorotan sintaks** dengan Shiki. Grammar yang didukung tercantum di `content/grammars.yaml`: HTML, JavaScript, CSS, React (jsx), Python, Shell, JSON, Diff, Markdown, dan TypeScript.
- **Daftar daftar isi (TOC)** dan gaya cetak (`src/astro/scripts/toc.js`, `public/assets/print.css`).
- **Web app manifest** (`public/manifest.webmanifest`).

## Prasyarat

- Node.js **>= 22.14.0** (field `engines` pada `package.json`)
- npm
- Git

## Instalasi

```bash
git clone https://github.com/Chalarangelo/30-seconds-of-code.git
cd 30-seconds-of-code
npm install
```

## Cara Penggunaan

Perintah berikut didefinisikan pada bagian `scripts` di `package.json`.

| Perintah | Fungsi |
| --- | --- |
| `npm run dev` | Menjalankan server pengembangan Astro di port 8000. Sebelumnya menjalankan `bin/prepare dev --fast-highlight`. |
| `npm start` | Menjalankan server pengembangan Astro di port 8000. Sebelumnya menjalankan `bin/prepare dev`. |
| `npm run watch` | Menjalankan `npm run dev` bersama `bin/prepare watch --fast-highlight`. |
| `npm run observe` | Menjalankan `npm run start` bersama `bin/prepare watch`. |
| `npm run build` | Membangun situs dengan `astro build`. Sebelumnya menjalankan `bin/prepare full`. |
| `npm run preview` | Pratinjau hasil build di port 9000. |
| `npm run create` | Menjalankan `bin/prepare create`. |
| `npm run create-component` | Menjalankan `bin/prepare create-component`. |
| `npm run console` | Menjalankan `bin/console`. |
| `npm test` | Menjalankan pengujian dengan Vitest. |

Contoh alur kerja:

```bash
# Pengembangan lokal
npm run dev

# Build produksi lalu pratinjau
npm run build
npm run preview
```

> Isi skrip `bin/prepare` dan `bin/console` tidak termasuk dalam materi yang diberikan, sehingga detail perilakunya tidak dapat dipastikan dari kode sumber.

## Arsitektur dan Struktur Folder

Proyek ini adalah situs berbasis [Astro](https://astro.build) (`srcDir: 'src/astro'`) dengan ES Modules (`"type": "module"`). Konten disimpan sebagai berkas di folder `content`, lalu dimuat ke model data dan diserialisasi untuk halaman.

```
├── content/            # Konten situs
│   ├── assets/         # Cover, ikon, ilustrasi, splash
│   ├── collections/    # Koleksi (css, git, html, js, python, react) + YAML (cheatsheets, main-listing, update-logs, webdev)
│   ├── components/     # scripts dan styles
│   ├── languages/      # Definisi bahasa (css, git, html, javascript, python, react)
│   ├── snippets/       # Artikel dan snippet per topik
│   └── *.yaml          # collection-template, grammars, hub, rankingEngine, redirects
├── logo/               # Sumber logo dan panduan logo
├── public/             # Aset statis (_headers, manifest.webmanifest, robots.txt, assets)
├── src/
│   ├── adapters/       # Adapter halaman
│   ├── astro/          # Komponen, layout, halaman, skrip, dan gaya Astro
│   ├── config/         # Pengaturan situs (settings.js)
│   ├── core/           # model.js, recordSet.js, serializer.js
│   ├── lib/            # Pemuat konten, pencarian, feed, sitemap, redirect, utilitas string
│   ├── models/         # collection, collectionSnippet, contentModel, language, snippet
│   ├── presenters/     # breadcrumb, cover, rekomendasi, sublink
│   └── serializers/    # Serializer halaman, pratinjau, hasil pencarian, dan konteks
├── astro.config.mjs
├── eslint.config.js
├── jsconfig.json       # Alias #src/* dan #spec/*
└── package.json
```

Alias impor yang tersedia: `#src/*` mengarah ke `./src/*`, dan `#spec/*` mengarah ke `./spec/*`.

## Metadata Paket

| Field | Nilai |
| --- | --- |
| Nama | `30-seconds-of-code` |
| Versi | `13.0.0` |
| Deskripsi | "30 seconds of code website." |
| Private | `true` |
| Tipe modul | `module` |
| Repositori | <https://github.com/Chalarangelo/30-seconds-of-code> |
| Pelacak isu | <https://github.com/Chalarangelo/30-seconds-of-code/issues> |
| Node.js | `>=22.14.0` |

**devDependencies** (semuanya adalah dependensi pengembangan; tidak ada `dependencies` runtime):

- Framework dan build: `astro` ^6.4.6, `sass` ^1.89.2, `sharp` ^0.34.2
- Pemrosesan Markdown: `unified` ^11.0.4, `remark-parse` ^11.0.0, `remark-gfm` ^4.0.0, `remark-rehype` ^11.1.2, `rehype-stringify` ^10.0.0, `rehype-unwrap-images` ^1.0.0, `hast-util-to-string` ^3.0.0, `unist-util-visit` ^5.0.0, `unist-util-visit-parents` ^6.0.1
- Penyorotan kode: `shiki` ^3.6.0, `@shikijs/colorized-brackets` ^3.2.2, `prismjs` ^1.30.0
- Utilitas: `front-matter` ^4.0.2, `fs-extra` ^11.3.0, `glob` ^11.1.0, `js-yaml` ^4.3.1
- Kualitas kode: `eslint` ^9.28.0, `eslint-config-prettier` ^10.1.2, `prettier` ^3.5.3, `prettier-plugin-astro` ^0.14.1
- Pengujian: `vitest` ^3.2.6

## Panduan Kontribusi

Proyek ini didukung komunitas. Kontribusi dapat berupa *Issue* atau *Pull Request* untuk perbaikan bug, peningkatan, typo, dan sejenisnya. Lihat [CONTRIBUTING.md](./CONTRIBUTING.md) untuk panduan lengkap.

Aturan utama (pelanggaran akan menyebabkan pull request ditutup):

- Selalu bersikap sopan dan hormat, serta ikuti arahan maintainer.
- Saat mengubah konten situs (perbaikan bug atau peningkatan), **hanya ubah berkas di bawah `content/snippets` atau `content/collections`**.

Panduan penulisan (ringkasan) mencakup:

- Gunakan ejaan Amerika, kalimat pendek (idealnya 20 kata atau kurang), dan tingkat bacaan Grade 10 atau lebih rendah.
- Gunakan kalimat aktif dan bentuk imperatif saat mendokumentasikan snippet kode.
- Gunakan blok kode multibaris dengan konteks bahasa untuk kode lebih dari satu baris.
- Sediakan teks alternatif untuk konten visual.

Proyek ini juga memiliki [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) dan panduan logo di [logo/logo-guidelines.md](./logo/logo-guidelines.md).

## Keamanan

Menurut [SECURITY.md](./SECURITY.md), versi 14.x.x didukung dan versi di bawah 14.x.0 tidak. Untuk melaporkan kerentanan, hubungi chalarangelo@gmail.com dengan detail temuan Anda.

> Catatan: `package.json` mencantumkan versi `13.0.0`, sedangkan `SECURITY.md` menyebut 14.x.x sebagai versi yang didukung. Ketidaksesuaian ini tidak dapat dijelaskan dari materi yang diberikan.

## Lisensi

Berkas `LICENSE` berisi **Creative Commons Attribution 4.0 International (CC BY 4.0)**, dan pengaturan situs merujuk ke <https://creativecommons.org/licenses/by/4.0/>. Namun, field `license` pada `package.json` bertuliskan `MIT`. Perbedaan ini tidak dapat diselesaikan dari materi yang diberikan, jadi periksa repositori resmi untuk kepastian lisensi.

## Penulis dan Kontak

- Penulis: **Angelos Chalaris** (`chalarangelo`), <https://chalarangelo.me>
- Pelaporan keamanan: chalarangelo@gmail.com
- Isu dan saran: <https://github.com/Chalarangelo/30-seconds-of-code/issues>