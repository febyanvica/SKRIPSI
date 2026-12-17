# moment

Parse, validate, manipulate, and display dates in JavaScript.

## Deskripsi Proyek

Moment.js adalah pustaka JavaScript tanpa dependensi runtime untuk mem-parsing, memvalidasi, memanipulasi, dan menampilkan tanggal serta waktu. Repositori ini merupakan codebase Moment.js 2.x yang dipelihara, dengan katalog locale yang besar dan riwayat kompatibilitas yang panjang.

Fitur utama yang dapat dipastikan dari kode sumber dan metadata:

- Parsing tanggal (termasuk strict parsing)
- Validasi tanggal
- Manipulasi tanggal (menambah/mengurangi unit waktu)
- Pemformatan dan penampilan tanggal
- Internasionalisasi (i18n) dan lokalisasi (l10n) melalui katalog locale yang luas
- Dukungan deklarasi TypeScript (termasuk deklarasi modern terpisah untuk TypeScript 3.1+)
- Dukungan entry point legacy (CommonJS, browser, Bower, Ender, Dojo, jspm, spm, Composer)

## Metadata Paket

| Field | Nilai |
|---|---|
| Nama | `moment` |
| Versi | `2.31.0` |
| Deskripsi | Parse, validate, manipulate, and display dates |
| Lisensi | MIT |
| Homepage | https://momentjs.com |
| Repositori | github:moment/moment |
| Bugs | https://github.com/moment/moment/issues |
| Kata kunci | `moment`, `date`, `time`, `i18n`, `l10n` |
| Main | `./moment.js` |
| Typings | `./moment.d.ts` |
| Package manager | `pnpm@11.22.0` |

Dependensi runtime: **tidak ada** (pustaka ini dependency-free; hal ini ditegaskan di `AGENTS.md`: "Moment has no runtime dependencies").

## Instalasi

Prasyarat pengembangan (dari `package.json`):

- Node.js: `^22.22.2 || ^24.15.0 || >=26.0.0` (devEngines)
- pnpm: `11.22.0` (packageManager)

Langkah setup pengembangan:

```bash
pnpm install
```

Untuk konsumen pustaka, `package.json` mendeklarasikan `engines.node` sebagai `*` (target runtime yang luas). Perintah instalasi via npm tidak tercantum secara eksplisit dalam materi yang diberikan, sehingga tidak dapat dipastikan dari kode sumber.

## Cara Penggunaan

Contoh kode tidak disertakan dalam materi yang diberikan, sehingga contoh pemakaian API tidak dapat dipastikan dari kode sumber. Yang dapat dipastikan dari deklarasi tipe (`moment.d.ts`) adalah bentuk signature fungsi utama:

```ts
declare function moment(inp?: moment.MomentInput, strict?: boolean): moment.Moment;
declare function moment(inp?: moment.MomentInput, format?: moment.MomentFormatSpecification, strict?: boolean): moment.Moment;
declare function moment(inp?: moment.MomentInput, format?: moment.MomentFormatSpecification, language?: string, strict?: boolean): moment.Moment;
```

Dokumentasi pemakaian lengkap tersedia di homepage proyek: https://momentjs.com.

## Fitur Utama

Berdasarkan deskripsi paket, deklarasi tipe, dan changelog:

- **Parsing** tanggal dengan dukungan strict parsing dan RFC2822
- **Validasi** tanggal (termasuk `Duration` yang memiliki validitas)
- **Manipulasi** tanggal (add/subtract, startOf/endOf, dsb.)
- **Pemformatan** tanggal dengan token format dan long date formats (`LTS`, `LT`, `L`, `LL`, `LLL`, `LLLL`, serta varian lowercase)
- **Relative time** dan **calendar** output
- **Duration** dengan `humanize`, `clone`, `as`, dan konversi unit
- **Locale** yang sangat banyak (ratusan file di `locale/` dan `src/locale/`), termasuk locale baru pada 2.31.0: Pashto (`ps`) dan Amharic Ethiopia (`am-et`)
- **Dukungan TypeScript** untuk TypeScript 1.8 hingga 7 (diuji melalui skrip `test:typescript`)
- **Dukungan era**, quarter, ISO week, day-of-year, weekday/isoWeekday

## Prasyarat

- **Runtime pustaka**: `engines.node` = `*`; pustaka tanpa dependensi runtime
- **Pengembangan**: Node `^22.22.2 || ^24.15.0 || >=26.0.0`, pnpm `11.22.0`
- **Kompatibilitas**: kode sumber dan tes di-lint sebagai ES2015; runtime smoke test standalone harus tetap dapat dieksekusi di Node 8; deklarasi `moment.d.ts` harus tetap dapat di-parse oleh TypeScript 1.8

## Arsitektur

Struktur folder utama (dari materi yang diberikan):

- `src/` — kode implementasi otoritatif
  - `src/lib/` — perilaku inti, terbagi dalam `create`, `duration`, `format`, `locale`, `moment`, `parse`, `units`, `utils`
  - `src/locale/` — definisi locale
  - `src/moment.js` — entry source
- `locale/` — locale hasil build (artefak rilis)
- `min/` — bundle minified (`moment.min.js`, `moment-with-locales.js`, `locales.js`, dll.)
- `dist/` — output build (direferensikan sebagai `jsnext:main`)
- `templates/` — template build (`default.js`, `empty.js`, `locale-header.js`)
- `scripts/` — tooling build, test, benchmark, rilis
- `ts3.1-typings/` — deklarasi TypeScript modern (3.1+)
- `typing-tests/` — tes tipe (`legacy/` dan `modern/`)
- `meteor/` — integrasi Meteor (`export.js`, `moment.js`, `package.js`, `test.js`)
- `.githooks/` — hook git (`post-checkout`, `pre-commit`)
- `.agents/skills/locale-review/` — skill review locale

Catatan dari `AGENTS.md`: `moment.js` root, `locale/`, `dist/`, `min/`, dan sebagian metadata paket legacy adalah artefak rilis yang di-generate; jangan diedit manual. `build/` dan `coverage/` adalah output lokal yang dapat dibuang.

## Panduan Kontribusi

Petunjuk kontribusi yang dapat dipastikan dari `AGENTS.md`:

- Jalankan `pnpm install` untuk menyiapkan dependensi pengembangan.
- Kode implementasi otoritatif berada di `src/`; tes mencerminkan pemisahan tersebut di `src/test/moment` dan `src/test/locale`. Tambahkan cakupan regresi di dekat perilaku yang diubah.
- Jangan mengedit artefak rilis hasil generate secara manual atau menyertakan output yang di-generate ulang dalam pull request biasa.
- Deklarasi tipe ditulis tangan; jaga `moment.d.ts` tetap dapat di-parse TypeScript 1.8 dan pertahankan deklarasi modern di `ts3.1-typings`.
- Gunakan `pnpm test -- --only=<test>` untuk tes terfokus selama pengembangan, lalu jalankan `pnpm validate` sebelum selesai.
- Jalankan `pnpm test:typescript` bila deklarasi, resolusi modul, isi paket, atau API publik berpotensi terpengaruh.
- Untuk review perubahan locale, ikuti skill `locale-review` di `.agents/skills/locale-review/SKILL.md`.

Panduan kontributor lebih lanjut dirujuk ke `CONTRIBUTING.md`, dan prosedur rilis ke `RELEASING.md`. Isi kedua file tersebut tidak disertakan dalam materi, sehingga detailnya tidak dapat dipastikan dari kode sumber.

Perintah pengembangan yang tersedia (dari `package.json`):

```bash
pnpm build            # build
pnpm build:custom     # build dengan --locales
pnpm test             # jalankan tes
pnpm test:watch       # tes dengan watch
pnpm test:coverage    # tes dengan cakupan (nyc)
pnpm test:typescript  # tes TypeScript 1.8–7
pnpm lint             # eslint + markdownlint + months-parse + format check
pnpm format           # prettier --write .
pnpm validate         # lint + test
pnpm benchmark        # benchmark
pnpm release          # alur rilis lengkap
```

## Lisensi

MIT. Lihat file `LICENSE`:

> Copyright (c) OpenJS Foundation and other contributors

## Kontak / Penulis

- Penulis yang tercatat di `composer.json`: **Tim Wood** (washwithcare@gmail.com)
- Header `moment.js`: Tim Wood, Iskren Chernev, Moment.js contributors
- Pelaporan bug: https://github.com/moment/moment/issues
- Pelaporan kerentanan keamanan: gunakan formulir **Report a vulnerability** di tab Security repositori; eskalasi ke OpenJS Foundation CNA di `security@lists.openjsf.org` bila perlu (lihat `SECURITY.md`)

## Keamanan

Lihat `SECURITY.md` dan `THREAT_MODEL.md`. Laporan di luar threat model (misalnya input tidak tepercaya ke global state setters, atau nama locale/format string tak tervalidasi) ditangani sebagai peningkatan robustness, bukan advisory keamanan. Versi 2.31.0 mencakup perbaikan keamanan CVE-2026-17495.

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada badge yang dideklarasikan dalam materi yang diberikan).