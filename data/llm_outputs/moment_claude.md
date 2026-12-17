# Moment.js

[![Lisensi: MIT](https://img.shields.io/badge/lisensi-MIT-blue.svg)](LICENSE)
[![Versi](https://img.shields.io/badge/versi-2.31.0-green.svg)](CHANGELOG.md)
[![Ekosistem](https://img.shields.io/badge/ekosistem-NPM-red.svg)](https://momentjs.com)
[![Dependensi runtime](https://img.shields.io/badge/dependensi%20runtime-0-brightgreen.svg)](package.json)

> Parse, validate, manipulate, and display dates

Moment.js adalah pustaka JavaScript untuk mengurai (*parse*), memvalidasi, memanipulasi, dan menampilkan tanggal dan waktu. Repositori ini adalah basis kode Moment.js 2.x yang masih dipelihara. Menurut `AGENTS.md`, pustaka ini menyediakan API tanggal dan waktu tanpa dependensi, dengan katalog locale yang besar dan riwayat kompatibilitas yang panjang.

- Beranda: <https://momentjs.com>
- Repositori: <https://github.com/moment/moment>
- Pelacak isu: <https://github.com/moment/moment/issues>

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur dan Struktur Folder](#arsitektur-dan-struktur-folder)
- [Pengembangan](#pengembangan)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Rilis](#rilis)
- [Keamanan](#keamanan)
- [Metadata Paket](#metadata-paket)
- [Lisensi](#lisensi)
- [Penulis dan Kontak](#penulis-dan-kontak)

## Fitur Utama

- Mengurai, memvalidasi, memanipulasi, dan menampilkan tanggal (deskripsi paket pada `package.json`).
- **Tanpa dependensi runtime.** `package.json` tidak memiliki `dependencies`, dan `AGENTS.md` melarang menambahkannya tanpa keputusan desain eksplisit.
- **Pengurai dengan mode ketat.** Deklarasi tipe menyebut bahwa strict parsing mewajibkan format dan input cocok persis, termasuk pembatasnya, serta menonaktifkan fallback ke konstruktor `Date` bawaan (`moment.d.ts`).
- **Katalog locale yang besar.** Folder `locale/` berisi 139 file locale, misalnya `af`, `ar`, `id`, `et`, `eu`, `fa`, `ja`, `zh-cn`, dan `x-pseudo`. Locale dapat dikonfigurasi lewat `moment.defineLocale(...)`.
- **Konfigurasi locale yang kaya**, yaitu nama bulan dan hari, format tanggal panjang (`LT`, `LTS`, `L`, `LL`, `LLL`, `LLLL`), `calendar`, `relativeTime`, `ordinal`, dan aturan minggu (`dow`, `doy`).
- **Durasi (`Duration`).** Tersedia `humanize`, `add`, `subtract`, `toISOString`, `isValid`, serta pembaca seperti `asHours` dan `asDays` (`moment.d.ts`).
- **Dukungan TypeScript.** Deklarasi tulisan tangan di `moment.d.ts` yang dapat diurai TypeScript 1.8, serta deklarasi modern di `ts3.1-typings/` untuk TypeScript 3.1+.
- **Banyak format distribusi.** UMD (CommonJS, AMD, dan global browser), bundel minifikasi di `min/`, dukungan Bower, Composer, Ender, Dojo, jspm, spm, dan Meteor (lihat [Metadata Paket](#metadata-paket)).

## Prasyarat

| Kebutuhan | Keterangan |
| --- | --- |
| Runtime pustaka | `engines.node` bernilai `*`. Pustaka ini menargetkan runtime yang jauh lebih luas daripada tooling pengembangan (`AGENTS.md`). |
| Node.js untuk pengembangan | `^22.22.2 \|\| ^24.15.0 \|\| >=26.0.0` (`devEngines`, `onFail: error`) |
| Package manager untuk pengembangan | `pnpm@11.22.0` (`packageManager`) |
| Smoke test runtime mandiri | Harus tetap dapat dijalankan di Node 8 (`AGENTS.md`) |

## Instalasi

Nama paket pada ekosistem NPM adalah `moment`.

> Perintah instalasi untuk pengguna akhir tidak tertulis eksplisit di materi yang diberikan. Perintah berikut hanya disimpulkan dari nama paket dan ekosistem.

```bash
npm install moment
```

Untuk mengembangkan repositori ini (`AGENTS.md`):

```bash
pnpm install
```

Skrip `pnpm:devPreinstall` menjalankan `scripts/install-hooks.js` untuk memasang Git hooks dari `.githooks/` (`post-checkout`, `pre-commit`). Anda juga dapat memasangnya manual dengan `pnpm hooks:install`.

Berkas `bower.json` dan `composer.json` juga tersedia untuk konsumen lama. Menurut `RELEASING.md`, berkas hasil build tetap di-commit di cabang 2.x karena Bower dan konsumen lama memasang langsung dari tag Git.

## Cara Penggunaan

> Contoh di bawah mengikuti tanda tangan fungsi pada `moment.d.ts` dan pola yang tampak di berkas locale. Bagian 1-4 dari kode sumber dipotong sehingga implementasi lengkap API tidak terlihat. Rujuk <https://momentjs.com> untuk dokumentasi penuh.

### Mengurai dan memvalidasi tanggal

`moment.d.ts` mendeklarasikan tiga bentuk pemanggilan: `moment(inp?, strict?)`, `moment(inp?, format?, strict?)`, dan `moment(inp?, format?, language?, strict?)`.

```js
var moment = require('moment');

// Mode ketat: format dan input harus cocok persis, termasuk pembatasnya.
var m = moment('10.12.2026', 'DD.MM.YYYY', true);

m.isValid(); // validasi hasil parsing
```

### Memuat dan mendefinisikan locale

Setiap berkas di `locale/` adalah modul UMD yang memanggil `moment.defineLocale(nama, konfigurasi)`. Di CommonJS, berkas locale mengambil `moment` lewat `require('../moment')`. Di AMD, ia bergantung pada `../moment`. Di browser, ia memakai `global.moment`.

```js
// Contoh pola yang dipakai locale/et.js (Estonia)
moment.defineLocale('et', {
    months: 'jaanuar_veebruar_märts_aprill_mai_juuni_juuli_august_september_oktoober_november_detsember'.split('_'),
    longDateFormat: {
        LT: 'H:mm',
        L: 'DD.MM.YYYY',
        LL: 'D. MMMM YYYY',
    },
    ordinal: '%d.',
    week: {
        dow: 1, // Senin adalah hari pertama dalam minggu
        doy: 4, // Minggu yang memuat 4 Januari adalah minggu pertama tahun
    },
});
```

### Membuat bundel kustom

Skrip `build:custom` menjalankan `node scripts/build.js --locales`. Argumen dan opsi lanjutan tidak dapat dipastikan dari kode sumber yang diberikan.

```bash
pnpm build:custom
```

## Arsitektur dan Struktur Folder

Kode implementasi yang otoritatif berada di `src/`. Berkas di root (`moment.js`, `locale/`, `dist/`, `min/`) adalah artefak rilis hasil generate dan **tidak boleh diedit manual** (`AGENTS.md`).

```text
.
├── .agents/skills/locale-review   # Alur kerja review perubahan locale
├── .githooks/                     # post-checkout, pre-commit
├── locale/                        # Locale hasil build (139 berkas)
├── meteor/                        # Integrasi Meteor
├── min/                           # Bundel minifikasi (moment, locales, moment-with-locales)
├── scripts/                       # Skrip build, test, rilis, dan utilitas
├── src/
│   ├── lib/                       # Perilaku inti
│   │   ├── create/  duration/  format/  locale/
│   │   └── moment/  parse/     units/   utils/
│   ├── locale/                    # Definisi locale (sumber)
│   └── moment.js
├── templates/                     # default.js, empty.js, locale-header.js
├── ts3.1-typings/moment.d.ts      # Deklarasi tipe modern (TS 3.1+)
├── typing-tests/                  # Uji tipe: legacy dan modern
├── moment.d.ts                    # Deklarasi tipe legacy (TS 1.x-3.0)
├── moment.js                      # Artefak build (UMD)
├── ender.js, dojo.profile.js      # Entry point dan profil legacy
├── bower.json, component.json, composer.json, package.json, pnpm-lock.yaml
└── AGENTS.md, CHANGELOG.md, CONTRIBUTING.md, LICENSE,
    RELEASING.md, SECURITY.md, THREAT_MODEL.md
```

Uji mencerminkan pemisahan yang sama: `src/test/moment` untuk perilaku inti dan `src/test/locale` untuk locale (`AGENTS.md`).

## Pengembangan

Skrip yang tersedia di `package.json`:

| Perintah | Fungsi |
| --- | --- |
| `pnpm test` | Menjalankan uji (`node scripts/test.js`) |
| `pnpm test -- --only=<test>` | Menjalankan uji tertentu selama pengembangan |
| `pnpm test:watch` | Mode *watch* pada `src` |
| `pnpm test:coverage` | Uji dengan cakupan (nyc) |
| `pnpm test:typescript` | Uji deklarasi tipe pada TypeScript 1.x sampai 7 |
| `pnpm lint` | ESLint, markdownlint, cek parse bulan, dan cek format Prettier |
| `pnpm format` / `pnpm format:check` | Menulis / memeriksa format Prettier |
| `pnpm validate` | `lint` + `test` |
| `pnpm build` | `node scripts/build.js` |
| `pnpm benchmark` | Menjalankan benchmark |
| `pnpm locale:authors` | `node scripts/locales.js` |

Alat pengembangan yang tercantum pada `devDependencies` mencakup ESLint, Prettier, QUnit, Rollup, nyc, Benchmark, markdownlint-cli2, npm-run-all2, UglifyJS, dan beberapa versi TypeScript.

## Panduan Kontribusi

Petunjuk berikut berasal dari `AGENTS.md`. Isi `CONTRIBUTING.md` tidak termasuk dalam materi yang diberikan.

- Pilih perubahan kecil dan konservatif yang menjaga perilaku publik, bentuk paket, dan konsumen lama. Jangan memodernisasi sintaks, metadata, atau format distribusi kecuali tugasnya mengharuskan.
- Ikuti gaya kode di sekitarnya. Sumber dan uji di-lint sebagai ES2015 dan tetap memakai `var` serta aturan `one-var`.
- Tambahkan uji regresi di dekat perilaku yang diubah, mengikuti gaya uji di sekitarnya.
- Jangan edit artefak hasil generate (`moment.js` di root, `locale/`, `dist/`, `min/`) dan jangan sertakan hasil regenerasi pada pull request biasa. Jangan jalankan `pnpm release` kecuali untuk persiapan rilis.
- Jaga `moment.d.ts` tetap dapat diurai TypeScript 1.8 dan pertahankan deklarasi modern di `ts3.1-typings`. Jalankan `pnpm test:typescript` bila deklarasi, resolusi modul, isi paket, atau API publik mungkin terpengaruh.
- Perubahan locale memerlukan uji khusus locale dan review berbasis bukti seperti dijelaskan di `CONTRIBUTING.md`. Untuk me-review perubahan locale, gunakan skill `locale-review` di `.agents/skills/locale-review/SKILL.md`.
- Jalankan `pnpm validate` sebelum selesai.
- Jangan menambahkan dependensi runtime tanpa keputusan desain eksplisit.

## Rilis

Ringkasan dari `RELEASING.md`:

1. Perbarui changelog dan versi dengan `pnpm release:bump-version x.y.z`.
2. Jalankan `pnpm release` untuk menguji proyek dan memperbarui berkas distribusi yang di-commit.
3. Review dan commit perubahan sumber, metadata, dan distribusi.
4. Pastikan cabang sumber yang dilindungi berstatus hijau.
5. Buat dan push tag versi polos yang sesuai, misalnya `2.31.0`.

Workflow rilis otomatis berjalan untuk tag versi. Ia memverifikasi SemVer dan kecocokan dengan `package.json`, menjalankan lint, uji runtime, dan build rilis, memeriksa reproduksibilitas tarball (SHA-256), menguji tarball termasuk deklarasi TypeScript 1.8 sampai 7, lalu menerbitkannya ke npm dengan provenance.

## Keamanan

Laporkan kerentanan **secara privat** melalui formulir **Report a vulnerability** GitHub pada tab Security repositori ini. **Jangan** membuat isu publik untuk masalah keamanan.

Jika tidak ada konfirmasi dalam 6 hari kerja, atau tidak ada kontak keamanan privat, Anda dapat mengeskalasi ke OpenJS Foundation CNA di `security@lists.openjsf.org`. Lihat [SECURITY.md](SECURITY.md) dan [THREAT_MODEL.md](THREAT_MODEL.md) untuk batasan apa yang dianggap kerentanan.

## Metadata Paket

| Kolom | Nilai |
| --- | --- |
| Nama | `moment` |
| Versi | `2.31.0` |
| Deskripsi | Parse, validate, manipulate, and display dates |
| Lisensi | MIT |
| Entry point (`main`) | `./moment.js` |
| `jsnext:main` | `./dist/moment.js` |
| Tipe (`typings`) | `./moment.d.ts` (TypeScript 3.1+ memakai `ts3.1-typings/*`) |
| Kata kunci | moment, date, time, i18n, l10n |
| `dependencies` | Tidak ada |
| `devDependencies` | `@eslint/js`, `benchmark`, `eslint`, `globals`, `markdownlint-cli2`, `npm-run-all2`, `nyc`, `prettier`, `qunit`, `rollup`, `typescript` (7.x), `typescript1` sampai `typescript6`, `uglify-js` |
| Berkas terbit (`files`) | `dist/`, `locale/`, `min/*`, `src/lib/`, `src/locale/`, `src/moment.js`, `ts3.1-typings/`, `CHANGELOG.md`, `ender.js`, `moment.d.ts`, `moment.js`, `dojo.profile.js` |

Metadata paket lain: Composer (`moment/moment`, tipe `component`), Bower (`main: moment.js`), `ender`, `dojoBuild`, `jspm`, dan `spm`.

Rilis terbaru di `CHANGELOG.md` adalah **2.31.0**. Rilis ini memuat perbaikan keamanan (CVE-2026-17495), sejumlah perbaikan bug, locale baru Pashto (`ps`) dan Amharik Ethiopia (`am-et`), serta pembaruan beberapa locale. Rincian lengkap ada di [CHANGELOG.md](CHANGELOG.md).

## Lisensi

Dirilis di bawah **Lisensi MIT**. Hak cipta (c) OpenJS Foundation dan kontributor lainnya. Lihat berkas [LICENSE](LICENSE).

## Penulis dan Kontak

- **Tim Wood**, `washwithcare@gmail.com` (tercatat di `composer.json`).
- Header `moment.js` mencatat penulis: Tim Wood, Iskren Chernev, dan kontributor Moment.js.
- Setiap berkas locale mencatat penulisnya sendiri pada header `//! author`. Daftarnya dapat dihasilkan dengan `pnpm locale:authors`.
- Pelaporan bug: <https://github.com/moment/moment/issues>. Pelaporan keamanan: lihat bagian [Keamanan](#keamanan).