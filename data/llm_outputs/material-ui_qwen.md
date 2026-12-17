# Material UI

Material UI adalah pustaka komponen React open-source yang mengimplementasikan Material Design dari Google. Pustaka ini sangat komprehensif dan dapat digunakan langsung untuk produksi.

## Fitur Utama

- **Komponen React**: Implementasi lengkap Material Design untuk React.
- **MUI System**: Utilitas CSS untuk membantu membangun desain kustom dengan lebih efisien.
- **Ikon Material Design**: Ikon Material Design yang didistribusikan sebagai komponen React SVG.
- **MUI Lab**: Laboratorium untuk modul Material UI baru dan eksperimental.
- **Codemod**: Skrip codemod untuk membantu migrasi versi.
- **Integrasi Next.js**: Utilitas untuk integrasi antara Material UI dan Next.js.
- **Dukungan Styling Engine**: Mendukung Emotion dan styled-components.
- **Generasi Dokumen LLM**: Skrip untuk menghasilkan dokumentasi yang dioptimalkan untuk LLM.

## Prasyarat

Sebelum memulai, pastikan lingkungan Anda memenuhi persyaratan berikut:
- **Node.js**: `>=22.23.5`
- **pnpm**: `12.25.1`
- **React**: `^17.0.0 || ^18.0.0 || ^19.0.0`

## Arsitektur Repositori

Repositori ini dikelola sebagai monorepo menggunakan `pnpm` workspace, `lerna`, dan `nx`. Struktur folder utama adalah sebagai berikut:

- `packages/`: Berisi paket-paket publik yang dipublikasikan ke NPM (contoh: `@mui/material`, `@mui/system`, `@mui/icons-material`, `@mui/lab`, `@mui/codemod`, `@mui/utils`, `@mui/types`, `@mui/styled-engine`, `@mui/material-nextjs`).
- `packages-internal/`: Berisi paket internal untuk pembangunan dokumentasi dan utilitas skrip (contoh: `@mui/internal-scripts`, `@mui/internal-markdown`, `@mui/internal-core-docs`).
- `scripts/`: Berisi otomasi untuk pembangunan API docs, LLM docs, scorecard aksesibilitas, dan rilis.
- `skills/`: Berisi konfigurasi skill untuk agen AI (Next.js, Styling, Tailwind, Theming).
- `netlify/`: Berisi edge functions dan functions untuk deployment.

## Instalasi dan Pengembangan Lokal

Untuk mengatur repositori ini secara lokal:

```bash
# Instal dependensi menggunakan pnpm
pnpm install

# Jalankan server pengembangan dokumentasi
pnpm docs:dev

# Atau gunakan perintah start yang menginstal dan menjalankan docs
pnpm start
```

## Perintah CLI yang Tersedia

Berikut adalah beberapa perintah utama yang tersedia di root `package.json`:

### Pembangunan (Build)
- `pnpm build`: Membangun semua paket (mengabaikan docs).
- `pnpm build:public`: Membangun hanya paket publik.

### Dokumentasi
- `pnpm docs:dev`: Menjalankan server pengembangan dokumentasi.
- `pnpm docs:api:build`: Membangun dokumentasi API untuk paket MUI.
- `pnpm docs:llms:build`: Membangun dokumentasi yang dioptimalkan untuk LLM.
- `pnpm docs:build`: Membangun dokumentasi secara penuh.

### Pengujian (Testing)
- `pnpm test:unit`: Menjalankan unit test menggunakan Vitest.
- `pnpm test:browser`: Menjalankan test untuk lingkungan browser.
- `pnpm test:e2e`: Menjalankan end-to-end test.
- `pnpm test:regressions`: Menjalankan test regresi visual.

### Utilitas & Rilis
- `pnpm release:version`: Menjalankan versioning dengan Lerna.
- `pnpm release:publish`: Mempublikasikan paket.
- `pnpm a11y:scorecard`: Menjalankan scorecard aksesibilitas.
- `pnpm typescript`: Menjalankan pengecekan tipe data TypeScript di semua paket.

## Metadata Paket

- **Nama Repositori**: `material-ui`
- **Versi Saat Ini**: `10.0.0-alpha.0`
- **Ekosistem**: NPM
- **Manajer Paket**: `pnpm@12.25.1`

### Paket Utama
- `@mui/material`
- `@mui/system`
- `@mui/icons-material`
- `@mui/lab`
- `@mui/codemod`
- `@mui/material-nextjs`
- `@mui/styled-engine`
- `@mui/styled-engine-sc`
- `@mui/private-theming`
- `@mui/utils`
- `@mui/types`

## Kontribusi

Untuk panduan kontribusi, silakan merujuk pada file `CONTRIBUTING.md` yang tersedia di root repositori.

Proyek ini menerima pendanaan melalui [OpenCollective](https://opencollective.com/mui-org).

## Kontak & Penulis

- **Penulis**: MUI Team
- **Masalah & Bug**: [GitHub Issues](https://github.com/mui/material-ui/issues)
- **Beranda**: [https://mui.com/material-ui/](https://mui.com/material-ui/)

## Lisensi

Proyek ini dilisensikan di bawah lisensi **MIT**.