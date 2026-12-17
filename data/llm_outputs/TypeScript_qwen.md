# TypeScript

TypeScript adalah bahasa untuk pengembangan JavaScript dalam skala aplikasi. Repositori ini berisi kompiler TypeScript dan language server. Sebagian besar pengembangan pada basis kode ini sekarang dilakukan menggunakan bahasa Go, dengan dukungan penuh untuk API JavaScript/TypeScript, WebAssembly, dan ekstensi VS Code.

## Prasyarat

Untuk membangun dan mengembangkan proyek ini, lingkungan Anda harus memenuhi spesifikasi berikut:
- **Node.js**: versi `>=22.18` (dengan `npm@11.21.1`)
- **Go**: versi `1.27`

## Instalasi dan Build

Proyek ini menggunakan `hereby` sebagai alat build dan task runner utama.

```bash
# Melihat semua tugas yang tersedia
npx hereby --tasks

# Build binary tsc
npx hereby build

# Build dan watch (termasuk mode debug)
npx hereby build:watch
npx hereby build:watch:debug --debug

# Format kode
npx hereby format

# Jalankan linter
npx hereby lint

# Setup git hooks
npm run setup-hooks
```

## Fitur Utama

- **Kompiler & Language Server Native**: Implementasi kompiler dan language server yang ditulis dalam Go untuk performa dan integrasi yang lebih baik.
- **API Modular**: Dukungan API Sinkron, Asinkron, dan utilitas AST (Scanner, Visitor, Factory, Clone).
- **Dukungan WebAssembly**: Build eksperimental untuk target `wasip1/wasm`.
- **Ekstensi VS Code Native**: Ekstensi `native-preview` (TypeScript 7) untuk integrasi editor.
- **Manajemen Preferensi**: Generator skema preferensi pengguna lintas bahasa (Go dan TypeScript).

## Cara Penggunaan

### Command Line Interface (CLI)
Binary `tsc` yang dibangun dapat dijalankan dengan mode khusus untuk Language Server dan API:
```bash
# Menjalankan Language Server
tsc --lsp

# Menjalankan mode API
tsc --api
```

### TypeScript API
Paket `@typescript/typescript` menyediakan berbagai ekspor modul untuk integrasi:
- `@typescript/typescript/sync` & `@typescript/typescript/async`
- `@typescript/typescript/wasm` (Transport WebAssembly)
- `@typescript/typescript/ast` (Utilitas AST, scanner, visitor, dll.)
- `@typescript/typescript/fs` & `@typescript/typescript/path`

## Pengujian (Testing)

Proyek ini menggunakan pendekatan *snapshot/baseline/golden tests*. Tes kompiler baru ditulis dalam file `.ts`/`.tsx` di `tsc/testdata/tests/cases/compiler/`.

```bash
# Menjalankan semua tes
npx hereby test

# Menjalankan tes kompiler spesifik
go -C ./tsc test -run='TestLocal/<nama_tes>' ./internal/testrunner

# Menjalankan tes API TypeScript (wajib untuk fitur API)
npx hereby validate --api

# Menerima baseline yang dihasilkan (setelah tes berjalan dan diverifikasi)
npx hereby baseline-accept
```

## Arsitektur

Struktur direktori utama dari repositori ini:
- `tsc/internal`: Berisi kode kompiler dan language server (Go).
- `packages/vscode-typescript`: Berisi ekstensi VS Code.
- `packages/typescript`: Berisi sumber API JavaScript dan paket npm.
- `packages/typescript-wasip1-wasm`: Dukungan eksperimental untuk WebAssembly.
- `tools`: Berisi alat repositori, generator, dan pipeline (Go).

## Panduan Kontribusi

Sebelum melakukan pekerjaan apa pun, silakan baca `CONTRIBUTING.md` dan `AGENTS.md`.
- **Alat Build**: Gunakan `hereby` untuk membangun, menjalankan tes, dan tugas lainnya.
- **Tes Konkurensi Go**: Gunakan `testing/synctest` untuk tes konkurensi dalam memori daripada *sleep* berbasis *wall-clock*.
- **Dependencies**: Jangan menambah atau mengubah dependensi yang ada kecuali diminta.
- **Debug Assertions**: Jangan menghapus *debug assertions* atau *panic calls* yang ada.

## Metadata Paket

- **Nama Repositori (Root)**: `@typescript/repo`
- **Nama Paket Utama**: `@typescript/typescript`
- **Versi Paket Utama**: `7.1.0`
- **Ekosistem**: Go & TypeScript/JavaScript
- **Penulis**: Microsoft Corp.

## Lisensi

Proyek ini dilisensikan di bawah **Apache License 2.0**. Lihat file `LICENSE.txt` untuk detail lengkapnya.

## Keamanan dan Dukungan

- **Keamanan**: Untuk melaporkan kerentanan keamanan, jangan gunakan GitHub Issues publik. Silakan laporkan melalui [Microsoft Security Response Center (MSRC)](https://msrc.microsoft.com/create-report). Lihat `SECURITY.md` untuk detail lebih lanjut.
- **Dukungan**: Gunakan [GitHub Issues](https://github.com/microsoft/TypeScript/issues) untuk melacak bug dan permintaan fitur. Untuk pertanyaan dan bantuan komunitas, gunakan tag `typescript` di Stack Overflow atau saluran `#typescript` di Discord.