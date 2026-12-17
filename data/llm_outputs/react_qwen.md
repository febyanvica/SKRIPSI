# React

React is a JavaScript library for building user interfaces.

## Metadata Paket
- **Nama:** react
- **Versi:** 19.3.0
- **Ekosistem:** NPM (Yarn Workspaces)
- **Homepage:** https://react.dev/
- **Repository:** https://github.com/react/react
- **Issues:** https://github.com/react/react/issues

## Lisensi & Penulis
- **Lisensi:** MIT
- **Copyright:** Copyright (c) Meta Platforms, Inc. and affiliates.

## Prasyarat
- **Node.js:** `>=0.10.0` (Catatan: Paket `eslint-plugin-react-hooks` memerlukan Node.js `>=18`)
- **Package Manager:** Yarn `1.22.22`

## Arsitektur Proyek
Repositori ini adalah monorepo yang dikelola menggunakan Yarn Workspaces. Struktur utama mencakup:
- `packages/`: Berisi paket-paket inti seperti `react`, `react-dom`, `react-reconciler`, `scheduler`, `eslint-plugin-react-hooks`, serta integrasi React Server Components (Webpack, Parcel, ESM, Turbopack) dan React DevTools.
- `compiler/`: Ekosistem React Compiler, termasuk Babel plugin, porting Rust (crates), VSCode extension (`react-forgive` / React Analyzer), MCP Server, dan Playground.
- `scripts/`: Skrip untuk build, release, testing, linting, dan CI.
- `flow-typed/`: Definisi tipe untuk Flow.

## Fitur Utama
- **Core API:** Mendukung Hooks (`useState`, `useEffect`, `useTransition`, `useOptimistic`, `useActionState`, `useSyncExternalStore`, dll), Components, Context, Suspense, Activity, dan ViewTransition.
- **Renderers:** `react-dom` (Browser, Node, Edge, Bun), `react-reconciler` (untuk custom renderer), `react-native-renderer`, dan `react-art`.
- **React Server Components (Flight):** Dukungan untuk berbagai bundler/environment melalui `react-server-dom-webpack`, `react-server-dom-parcel`, `react-server-dom-esm`, dan `react-server-dom-turbopack`.
- **React Compiler:** Kompilasi otomatis untuk memoization, tersedia sebagai Babel plugin, Rust crate, ESLint plugin, dan VSCode extension (`react-forgive`).
- **React DevTools:** Ekstensi browser (Chrome, Firefox, Edge), standalone, inline, dan integrasi Chrome DevTools MCP.
- **Tooling:** `eslint-plugin-react-hooks` (Rules of Hooks, Exhaustive Deps), `react-refresh`, dan `scheduler`.

## Instalasi
Proyek ini menggunakan Yarn Workspaces. Untuk menginstal dependensi di seluruh workspace:
```bash
yarn install
```

## Cara Penggunaan (Perintah CLI)
Berikut adalah beberapa skrip yang tersedia dari `package.json` root dan `compiler`:

### Root Repository
- **Build:** `yarn build` (Membangun semua release channels)
- **Testing:**
  - `yarn test` (Menjalankan test suite)
  - `yarn test-stable` (Release channel stable)
  - `yarn test-www` (Release channel www-modern)
- **Linting & Formatting:**
  - `yarn lint` (Menjalankan ESLint)
  - `yarn flow` (Menjalankan Flow type checker)
  - `yarn prettier-all` (Format semua kode menggunakan Prettier)
- **Utilitas:**
  - `yarn extract-errors` (Ekstrak error codes)
  - `yarn generate-changelog` (Generate changelog)

### React Compiler
Masuk ke direktori `compiler` atau gunakan workspace commands:
- **Build Compiler:** `yarn workspace babel-plugin-react-compiler build`
- **Testing Compiler:** `yarn workspace babel-plugin-react-compiler test`
- **Playground:** `yarn dev` (dari root) atau `yarn workspace playground run dev`
- **Snap (Snapshot Testing):** `yarn snap`

## Panduan Kontribusi
Panduan kontribusi, tata tertib, dan keamanan dapat ditemukan pada file berikut di root repositori:
- `CONTRIBUTING.md`
- `CODE_OF_CONDUCT.md`
- `SECURITY.md`
- `CLAUDE.md` (Instruksi khusus untuk agen AI/asisten)