# 30 seconds of code

Website untuk **30 seconds of code** — kumpulan artikel dan snippet coding untuk meningkatkan kemampuan pengembangan perangkat lunak. Repositori ini berisi kode sumber untuk situs web `30secondsofcode.org`.

## Deskripsi

Berdasarkan `package.json`, proyek ini adalah *"30 seconds of code website"* (versi `13.0.0`), bersifat `private`, dan menggunakan modul ESM (`"type": "module"`). Situs dibangun dengan **Astro** dan menyajikan konten berupa artikel/snippet dalam beberapa bahasa (CSS, Git, HTML, JavaScript, Python, React) serta koleksi artikel, cheatsheet, dan update log.

Konten disimpan sebagai file Markdown/YAML di direktori `content/`, lalu diproses menjadi halaman statis dan data pencarian.

## Fitur utama

- **Konten multi-bahasa**: snippet dan artikel untuk CSS, Git, HTML, JavaScript, Python, dan React (lihat `content/languages/*.yaml` dan `content/snippets/`).
- **Koleksi artikel**: pengelompokan snippet ke dalam koleksi bertopik (`content/collections/`, `content/hub.yaml`), termasuk koleksi unggulan.
- **Pencarian**: pembuatan indeks pencarian (`src/lib/searchIndex.js`, `src/lib/search/`) dengan tokenisasi, stemming (Porter stemmer), stop words, dan filter token.
- **Feed RSS dan sitemap**: pembuatan `feed.xml` (`src/lib/feed.js`) dan `sitemap.xml` (`src/lib/sitemap.js`).
- **Redirects**: pengelolaan pengalihan URL dari `content/redirects.yaml` (`src/lib/redirects.js`).
- **Dukungan cetak**: stylesheet khusus cetak (`public/assets/print.css`).
- **Tema/aset**: aset cover, ikon, ilustrasi, dan splash (`content/assets/`, `public/assets/`).
- **Panduan logo**: aturan penggunaan logo (`logo/logo-guidelines.md`).

## Prasyarat

- **Node.js** `>=22.14.0` (dari `package.json` → `engines`).
- **npm** (dipakai melalui skrip `package.json`).

## Instalasi

```bash
git clone https://github.com/Chalarangelo/30-seconds-of-code.git
cd 30-seconds-of-code
npm install
```

## Penggunaan

Perintah tersedia melalui skrip `npm` di `package.json`:

| Perintah | Aksi |
| --- | --- |
| `npm run dev` | Menjalankan server pengembangan Astro pada port `8000` (didahului `predev`) |
| `npm start` | Menjalankan server Astro pada port `8000` (didahului `prestart`) |
| `npm run watch` | Menjalankan `dev` sekaligus proses `watch` |
| `npm run observe` | Menjalankan `start` sekaligus proses `watch` |
| `npm run build` | Build produksi Astro (didahului `prebuild`) |
| `npm run preview` | Pratinjau hasil build pada port `9000` |
| `npm run create` | Menjalankan `bin/prepare create` |
| `npm run create-component` | Menjalankan `bin/prepare create-component` |
| `npm run console` | Menjalankan `bin/console` |
| `npm test` | Menjalankan pengujian dengan Vitest |

Catatan: detail perilaku `bin/prepare` dan `bin/console` tidak dapat dipastikan dari kode sumber yang diberikan.

## Arsitektur

Struktur folder utama:

- `content/` — sumber konten: `snippets/`, `collections/`, `languages/`, `components/`, `assets/`, serta file YAML seperti `hub.yaml`, `grammars.yaml`, `redirects.yaml`, `rankingEngine.yaml`.
- `src/` — kode sumber aplikasi:
  - `core/` — `model.js`, `recordSet.js`, `serializer.js` (fondasi model data).
  - `models/` — `snippet.js`, `collection.js`, `language.js`, `collectionSnippet.js`, `contentModel.js`.
  - `serializers/` dan `presenters/` — serialisasi data halaman dan presentasi.
  - `lib/` — utilitas: pencarian (`search/`, `searchIndex.js`), feed, sitemap, redirects, loader, string utils, dll.
  - `adapters/` — adaptor halaman (`page.js`, `page/`).
  - `astro/` — komponen, layout, halaman, skrip, dan style Astro.
  - `config/settings.js` — konfigurasi situs (nama, URL, path output, pengaturan presentasi, dsb.).
- `public/` — aset publik, `_headers`, `manifest.webmanifest`, `robots.txt`, `print.css`.
- `logo/` — aset dan panduan logo.
- File konfigurasi: `astro.config.mjs`, `eslint.config.js`, `jsconfig.json`, `globals.js`, `consts.ts`.

## Kontribusi

Pedoman kontribusi tersedia di `CONTRIBUTING.md`:

- Laporkan bug, perbaikan, atau typo melalui Issue atau Pull Request.
- Selalu bersikap sopan dan hormat kepada orang lain.
- Saat mengubah konten situs, **hanya ubah file di `content/snippets` atau `content/collections`**.
- Ikuti pedoman penulisan (bahasa, gaya, kapitalisasi, tanda baca, terminologi, dsb.) yang dirinci dalam `CONTRIBUTING.md`.

Proyek juga memiliki `CODE_OF_CONDUCT.md` (Contributor Covenant v2.1).

## Lisensi

- Metadata `package.json` menyatakan lisensi **MIT**.
- File `LICENSE` berisi **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
- `src/astro/settings.js` dan `src/config/settings.js` merujuk ke `https://creativecommons.org/licenses/by/4.0/`.

Catatan: terdapat perbedaan antara lisensi di metadata (`MIT`) dan isi file `LICENSE` (`CC BY 4.0`); keduanya dicatat apa adanya dari materi.

## Kontak dan penulis

- Penulis: `chalarangelo` (dari `package.json`); nama pemilik di `src/astro/settings.js`: **Angelos Chalaris** (`https://chalarangelo.me`).
- Repositori: `https://github.com/Chalarangelo/30-seconds-of-code`
- Laporan bug: `https://github.com/Chalarangelo/30-seconds-of-code/issues`
- Keamanan: hubungi `chalarangelo@gmail.com` (dari `SECURITY.md`). Versi yang didukung: `14.x.x`; versi `< 14.x.0` tidak didukung.

## Metadata paket

- **Nama**: `30-seconds-of-code`
- **Versi**: `13.0.0`
- **Private**: `true`
- **Tipe modul**: `module`
- **Ekspor**: `./index.js`
- **Node engine**: `>=22.14.0`
- **Browserlist**: `> 0.5% and last 4 versions and not dead and not ie>0 and not op_mini all and not and_uc>0 and not edge<79`

### Dependensi pengembangan (devDependencies)

`@shikijs/colorized-brackets`, `astro`, `eslint`, `eslint-config-prettier`, `front-matter`, `fs-extra`, `glob`, `hast-util-to-string`, `js-yaml`, `prettier`, `prettier-plugin-astro`, `prismjs`, `rehype-stringify`, `rehype-unwrap-images`, `remark-gfm`, `remark-parse`, `remark-rehype`, `sass`, `sharp`, `shiki`, `unified`, `unist-util-visit`, `unist-util-visit-parents`, `vitest`.

### Import alias

- `#src/*` → `./src/*`
- `#spec/*` → `./spec/*`

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada badge yang tercantum dalam materi).