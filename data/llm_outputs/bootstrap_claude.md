# Bootstrap

The most popular front-end framework for developing responsive, mobile first projects on the web.

Versi saat ini: **6.0.0-alpha.2** (rilis pra-stabil / alpha) · Lisensi: [MIT](LICENSE) · Situs: <https://getbootstrap.com/>

> Dokumen ini disusun hanya dari kode sumber, struktur folder, dan metadata paket yang tersedia. Informasi yang tidak dapat dipastikan dari materi tersebut ditandai secara eksplisit.

## Daftar Isi

- [Tentang](#tentang)
- [Fitur](#fitur)
- [Instalasi dan Penggunaan](#instalasi-dan-penggunaan)
- [Struktur Repositori](#struktur-repositori)
- [Pengembangan](#pengembangan)
- [Konvensi Kode](#konvensi-kode)
- [Dokumentasi](#dokumentasi)
- [Keamanan](#keamanan)
- [Kontribusi dan Tata Perilaku](#kontribusi-dan-tata-perilaku)
- [Lisensi](#lisensi)

## Tentang

Bootstrap adalah toolkit front-end yang menyediakan sistem grid, komponen siap pakai, utilitas, dan plugin JavaScript. Kode sumber Sass berada di `scss/`, kode sumber TypeScript di `js/src/`, dan situs dokumentasi di `site/`.

- Nama paket NPM: `bootstrap`
- Nama paket Composer: `twbs/bootstrap`
- Nama paket Meteor: `twbs:bootstrap`
- Kata kunci: css, sass, mobile-first, responsive, front-end, framework, web

## Fitur

### Komponen JavaScript

Diekspor dari `js/src/index.ts`:

`Alert`, `Button`, `Carousel`, `Collapse`, `Combobox`, `Datepicker`, `Dialog`, `Menu`, `NavOverflow`, `Drawer`, `Strength`, `OtpInput`, `Popover`, `Range`, `ScrollSpy`, `Tab`, `Toast`, `Toggler`, `Tooltip`.

Catatan dari kode sumber:

- Semua komponen turunan dari `BaseComponent`.
- Komponen berbasis posisi (menu, tooltip, popover) memakai [Floating UI](https://floating-ui.com/) (`@floating-ui/dom`).
- `Datepicker` memerlukan `vanilla-calendar-pro` (lihat [Dependensi](#dependensi)).
- Data API memakai atribut `data-bs-*`, misalnya `data-bs-toggle="button"`, `"dialog"`, `"drawer"`, `"menu"`, dan `"tab"`. `Alert` memakai pemicu tutup (`close`) melalui `data-bs-dismiss`.
- `Tab` mendukung navigasi keyboard (`ArrowLeft`, `ArrowRight`, `ArrowUp`, `ArrowDown`, `Home`, `End`).
- `Menu` mendukung navigasi keyboard, submenu, dan penempatan responsif.

### Stylesheet (Sass)

File entri di `scss/`:

| File | Fungsi |
| --- | --- |
| `scss/bootstrap.scss` | Bundel utama (`dist/css/bootstrap.css`) |
| `scss/bootstrap-grid.scss` | Hanya grid |
| `scss/bootstrap-reboot.scss` | Hanya reboot |
| `scss/bootstrap-utilities.scss` | Hanya utilitas |

Kelompok modul di `scss/`:

- **Layout**: `breakpoints`, `containers`, `grid`
- **Content**: `blockquote`, `images`, `lists`, `prose`, `reboot`, `tables`
- **Forms**: `check`, `combobox`, `datepicker`, `floating-labels`, `form-control`, `form-field`, `form-range`, `input-group`, `otp-input`, `radio`, `strength`, `switch`, `validation`, dan lainnya
- **Buttons**: `button`, `button-group`, `close`
- **Komponen**: `accordion`, `alert`, `avatar`, `badge`, `banner`, `breadcrumb`, `card`, `carousel`, `chip`, `dialog`, `drawer`, `list-group`, `menu`, `nav`, `nav-overflow`, `navbar`, `pagination`, `placeholder`, `popover`, `progress`, `spinner`, `stepper`, `toasts`, `tooltip`
- **Helpers**: `focus-ring`, `hover-lift`, `icon-link`, `position`, `stacks`, `stretched-link`, `text-truncation`, `theme-colors`, `visually-hidden`, `vr`
- **Utilitas**: API utilitas di `scss/utilities/_api.scss`
- **Mixins**: tersedia di `scss/mixins/`

Teknik yang digunakan menurut konvensi proyek:

- Sistem token: token komponen berupa map SCSS berisi CSS custom property, digabung lewat `defaults()` dan dikeluarkan dengan `@include tokens($map)`.
- CSS layers dengan urutan: `colors, config, root, reboot, layout, content, forms, components, custom, helpers, utilities`.
- CSS modern seperti `color-mix()`, `light-dark()`, dan properti logis.

## Instalasi dan Penggunaan

### Via CDN (jsDelivr)

Berikut URL untuk versi `6.0.0-alpha.2` (dari `config.yml`):

```html
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/css/bootstrap.min.css"
  integrity="sha384-MKn5NWVBEuQXJE7TSKSgPUmMiSCmVTfCsR+VSSeQpHnoyJQZZFn/kBn+Ht5jZDPQ"
  crossorigin="anonymous">

<script
  src="https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/js/bootstrap.bundle.min.js"
  integrity="sha384-+PW0IDVGGwmpaBQvcXY+W0BcpHpITFB3dSfSoGvDdHtLbrLpSbpGcvtQRM/BJpz+"
  crossorigin="anonymous"></script>
```

Tersedia juga `dist/js/bootstrap.min.js` (tanpa bundel) dengan hash `sha384-3Yo3YCoxUQZoPH8he5dQIEAZ/k/vBTLYf1CFU5hE7GYPzQZu3dYpWvBwWKxN+HJZ`.

### Unduhan

Dari `config.yml`:

- Kode sumber: <https://github.com/twbs/bootstrap/archive/v6.0.0-alpha.2.zip>
- Berkas dist: <https://github.com/twbs/bootstrap/releases/download/v6.0.0-alpha.2/bootstrap-6.0.0-alpha.2-dist.zip>
- Contoh: <https://github.com/twbs/bootstrap/releases/download/v6.0.0-alpha.2/bootstrap-6.0.0-alpha.2-examples.zip>

### Via NPM

Paket dipublikasikan dengan nama `bootstrap` di ekosistem NPM. Perintah instalasi dan konfigurasi bundler yang tepat tidak dapat dipastikan dari materi yang diberikan. Repositori memuat panduan di folder `skills/`, antara lain `bootstrap-npm`, `bootstrap-v6-install`, `bootstrap-vite`, `bootstrap-webpack`, dan `bootstrap-parcel`.

Titik masuk paket (dari `package.json`):

| Field | Nilai |
| --- | --- |
| `exports["."]` | `./js/dist/index.js` (tipe: `./js/dist/index.d.ts`) |
| `sass` | `scss/bootstrap.scss` |
| `style` | `dist/css/bootstrap.css` |
| Subpath ekspor | `./js/src/*`, `./js/dist/*`, `./dist/js/*`, `./dist/css/*`, `./scss/*` |

Paket berformat ESM (`"type": "module"`).

### Dependensi

`peerDependencies` dari `package.json`:

- `@floating-ui/dom` `^1.8.0`
- `vanilla-calendar-pro` `^3.4.2`

### Contoh penggunaan JavaScript

Nama komponen diekspor dari `js/src/index.ts`. Konstruktor `Toast` menerima elemen dan konfigurasi opsional (`autohide`, `delay`; bawaan: `true` dan `5000`):

```js
import { Toast } from 'bootstrap'

const toast = new Toast(document.querySelector('#my-toast'), { delay: 3000 })
```

Opsi bawaan beberapa komponen (dari kode sumber):

| Komponen | Opsi bawaan |
| --- | --- |
| `Toast` | `autohide: true`, `delay: 5000` |
| `Dialog` | `backdrop: true`, `keyboard: true`, `modal: true` |
| `Drawer` | `backdrop: true`, `keyboard: true`, `scroll: false` |
| `Range` | `bubble: false`, `formatter: null` |
| `Menu` | `autoClose: true`, `placement`, `offset: [0, 2]`, `strategy: 'absolute'`, `submenuTrigger: 'both'`, dan lainnya |

Contoh API komponen: `Alert#close()` dan `Tab#show()` bersifat asinkron (mengembalikan `Promise<void>`).

## Struktur Repositori

```text
bootstrap
├── js/src/            Sumber TypeScript komponen (entri: index.ts)
│   ├── dom/           Event handler, selector engine, manipulator
│   └── util/          Fungsi utilitas
├── scss/              Sumber Sass (layout, content, forms, buttons, helpers, mixins, utilities, komponen)
├── site/              Situs dokumentasi (Astro + MDX)
│   ├── data/          Data YAML (breakpoints, colors, plugins, sidebar, dll.)
│   ├── src/           Halaman, konten, layout, komponen, plugin, SCSS situs
│   └── static/        Berkas statis
├── skills/            Panduan (SKILL.md) untuk instalasi, migrasi, bundler, komponen, dan sistem warna
├── nuget/             Spesifikasi paket NuGet (bootstrap.nuspec, bootstrap.sass.nuspec)
├── .cursor/skills/    Skill rilis (bootstrap-release)
├── AGENTS.md          Panduan untuk agen pengodean AI
├── config.yml         Konfigurasi situs/rilis (versi, CDN, unduhan)
├── package.json       Metadata dan skrip NPM
├── composer.json      Metadata Composer
├── package.js         Metadata paket Meteor
├── eslint.config.js, stylelint.config.mjs, tsconfig.json, pagefind.yml
├── CODE_OF_CONDUCT.md, SECURITY.md, LICENSE
```

Folder `build/`, `dist/`, `js/dist/`, dan `_site/` dirujuk oleh skrip dan konfigurasi, tetapi isinya tidak disertakan dalam materi. `dist/`, `_site/`, dan `js/dist/` adalah keluaran hasil build dan tidak boleh diedit manual.

## Pengembangan

### Prasyarat

Versi Node.js dan npm yang dibutuhkan tidak dapat dipastikan dari materi. Instal dependensi proyek dengan npm (repositori memuat `package-lock.json`).

### Skrip utama

Dari `package.json` dan `AGENTS.md`:

| Perintah | Fungsi |
| --- | --- |
| `npm start` | Server pengembangan (watch + Astro, port 9001) |
| `npm run dist` | Build CSS dan JS penuh |
| `npm run css` | Kompilasi, prefix, dan minify CSS |
| `npm run js` | Kompilasi dan minify JS (termasuk emisi tipe `.d.ts`) |
| `npm run css-lint` | Lint CSS/SCSS |
| `npm run js-lint` | Lint JavaScript/TypeScript |
| `npm run js-typecheck` | Pengecekan tipe TypeScript |
| `npm run js-test` | Tes unit dan integrasi JS |
| `npm run css-test` | Tes Sass |
| `npm run docs-build` | Build situs dokumentasi |
| `npm run docs-serve` | Jalankan server dokumentasi |
| `npm run lint` | Seluruh lint (JS, tipe, CSS, lockfile, docs) |
| `npm test` | Suite tes penuh (lint, dist, tes, docs) |
| `npm run release` | Proses rilis (dist, SRI, build docs, zip) |

### Perangkat build dan uji

- **Sass** untuk kompilasi stylesheet, **PostCSS** dengan Autoprefixer untuk prefix, **lightningcss** dan **terser** untuk minifikasi.
- **Rolldown** untuk build JavaScript, **TypeScript** (`tsc`) untuk pengecekan tipe dan emisi `.d.ts`.
- **Vitest** (mode browser dengan Playwright/Chromium) untuk tes unit, spesifikasi di `js/tests/unit/*.spec.js`. Ambang cakupan: 90/88/90/90.
- **ESLint**, **Stylelint**, **markdownlint**, **Prettier**, **cspell** untuk kualitas kode dan dokumen.
- **Astro** dan **Pagefind** untuk situs dokumentasi dan pencarian.

## Konvensi Kode

Ringkasan dari `AGENTS.md`:

**SCSS**

- Penamaan variabel: `$component-state-property-size` (contoh: `$nav-link-disabled-color`).
- Gunakan `@use` / `@forward`, bukan `@import`.
- Variabel memakai `!default` (kecuali variabel lokal).
- Hindari properti mentah `border-radius` / `transition` (gunakan mixin), `lighten()` / `darken()`, serta `border: none` / `outline: none`.
- Pilih properti logis (misalnya `padding-inline-start`).

**JavaScript / TypeScript**

- TypeScript dengan ESM saja, tanpa titik koma, indentasi 2 spasi.
- Impor memakai ekstensi `.js`.
- Tsconfig ketat dengan `verbatimModuleSyntax` dan `erasableSyntaxOnly`.
- Komponen turunan `BaseComponent`; anggota instance berawalan `_` bersifat `protected`.
- Konstanta standar: `NAME`, `DATA_KEY`, `EVENT_KEY`, `VERSION`.

**Format**: 2 spasi, UTF-8, akhir baris LF, hapus spasi di akhir baris, baris baru di akhir berkas. Pertahankan tanda baca tipografis (apostrof dan kutip melengkung).

**Commit dan PR**: pesan commit singkat dan menjelaskan alasan perubahan; deskripsi PR berupa daftar poin ringkas; rujuk isu dengan `Fixes #{issue}`, `Closes #{issue}`, atau `Supersedes #{pr}`.

## Dokumentasi

Dokumentasi berada di `site/` (Astro + MDX, konten di `site/src/content/docs/`) dan dipublikasikan di <https://getbootstrap.com/>. Untuk menjalankannya secara lokal, gunakan `npm run docs-serve` atau `npm start`.

Tautan terkait dari `config.yml`:

- Blog: <https://blog.getbootstrap.com/>
- Bootstrap Icons: <https://icons.getbootstrap.com/>
- Contoh: <https://github.com/twbs/examples/tree/main>
- Repositori: <https://github.com/twbs/bootstrap>
- Open Collective: <https://opencollective.com/bootstrap>

## Keamanan

Untuk melaporkan masalah keamanan, kirim email ke [security@getbootstrap.com](mailto:security@getbootstrap.com) dengan kata "SECURITY" pada baris subjek. Tim menargetkan konfirmasi laporan dalam 3 hari kerja. Detail lengkap ada di [SECURITY.md](SECURITY.md).

## Kontribusi dan Tata Perilaku

- Laporkan bug di <https://github.com/twbs/bootstrap/issues>.
- Tata perilaku komunitas: lihat [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Panduan kontribusi (misalnya `CONTRIBUTING.md`): tidak dapat dipastikan dari kode sumber.
- Dukung proyek melalui [GitHub Sponsors](https://github.com/sponsors/twbs) atau [Open Collective](https://opencollective.com/bootstrap).

## Penulis

The Bootstrap Authors ([daftar kontributor](https://github.com/twbs/bootstrap/graphs/contributors)). Penulis awal menurut `composer.json`: Mark Otto dan Jacob Thornton.

## Lisensi

Dirilis di bawah [Lisensi MIT](LICENSE). Hak cipta © 2011–2026 The Bootstrap Authors.