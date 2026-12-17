# React

[![Lisensi: MIT](https://img.shields.io/badge/lisensi-MIT-blue.svg)](./LICENSE)
[![npm: react](https://img.shields.io/npm/v/react.svg?label=npm%20react)](https://www.npmjs.com/package/react)

React adalah pustaka JavaScript untuk membangun antarmuka pengguna (deskripsi dari `packages/react/package.json`). Repositori ini adalah monorepo (Yarn workspaces) yang memuat paket inti React, renderer, DevTools, ESLint plugin, serta React Compiler.

> Dokumen ini disusun dari materi yang tersedia: struktur folder, `package.json`, dan sebagian kode sumber. Bagian yang tidak dapat dipastikan ditandai secara eksplisit.

## Daftar Isi

- [Deskripsi Proyek](#deskripsi-proyek)
- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Metadata Paket](#metadata-paket)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak](#kontak)

## Deskripsi Proyek

- **Tujuan:** menyediakan pustaka untuk membangun antarmuka pengguna (`"React is a JavaScript library for building user interfaces."`).
- **Halaman proyek:** <https://react.dev/>
- **Repositori:** <https://github.com/react/react> (dari field `repository` di `package.json`)
- **Ekosistem:** NPM
- **Struktur:** monorepo privat (`"private": true`) dengan `workspaces: ["packages/*"]`. Paket-paket di dalamnya dipublikasikan secara terpisah.

## Fitur Utama

Berikut yang dapat dipastikan dari ekspor `packages/react/index.js` dan metadata paket.

**API React (`react`)**

- Komponen dan elemen: `Component`, `PureComponent`, `Fragment`, `StrictMode`, `Profiler`, `Suspense`, `Activity`, `ViewTransition`
- Pembuatan dan manipulasi elemen: `createElement`, `cloneElement`, `isValidElement`, `createRef`, `createContext`, `forwardRef`, `memo`, `lazy`, `Children`
- Hooks: `useState`, `useReducer`, `useEffect`, `useLayoutEffect`, `useInsertionEffect`, `useMemo`, `useCallback`, `useRef`, `useContext`, `useId`, `useDebugValue`, `useDeferredValue`, `useImperativeHandle`, `useSyncExternalStore`, `useTransition`, `useOptimistic`, `useActionState`, `useEffectEvent`
- API lain: `use`, `cache`, `cacheSignal`, `startTransition`, `addTransitionType`, `version`
- Entry point JSX: `react/jsx-runtime` dan `react/jsx-dev-runtime`
- Entry point `react-server` (kondisi `exports`) untuk React Server Components
- `react/compiler-runtime` untuk runtime hasil React Compiler

**Renderer dan paket terkait**

- `react-dom`: binding DOM, termasuk `client`, `server` (varian `node`, `browser`, `edge`, `bun`), `static`, `profiling`, `test-utils`
- `react-reconciler`: paket untuk membuat renderer kustom
- `react-test-renderer`: renderer untuk snapshot testing
- `react-art`: menggambar grafik vektor dengan React (berbasis pustaka ART)
- `react-native-renderer`, `react-noop-renderer`, `react-markup`
- `scheduler`: penjadwal kooperatif untuk lingkungan browser
- `react-is`: pengecekan jenis (brand checking) elemen React
- `react-refresh`: runtime dan plugin Babel untuk Fast Refresh
- `use-sync-external-store` dan `use-subscription`: shim/hook untuk berlangganan sumber data eksternal
- Binding React Server Components: `react-server-dom-webpack`, `react-server-dom-turbopack`, `react-server-dom-parcel`, `react-server-dom-esm`, `react-server-dom-unbundled`, `react-server-dom-fb`

**Perkakas pengembang**

- `react-devtools`: aplikasi DevTools mandiri (perintah `react-devtools`), ditambah `react-devtools-core`, `react-devtools-inline`, `react-devtools-extensions` (folder `chrome`, `edge`, `firefox`), `react-devtools-shell`, `react-devtools-fusebox`, `react-devtools-cdt-mcp`
- `eslint-plugin-react-hooks`: aturan ESLint untuk React Hooks
- **React Compiler** (folder `compiler/`): `babel-plugin-react-compiler`, `react-compiler-runtime`, `react-compiler-healthcheck`, `snap` (alat snapshot testing), `playground` (aplikasi Next.js), `react-forgive` (ekstensi VS Code / LSP), `react-mcp-server` (server MCP eksperimental), serta crate Rust `react_compiler_*` (`compiler/crates`)

## Prasyarat

| Kebutuhan | Keterangan |
| --- | --- |
| Package manager | Yarn `1.22.22` (`"packageManager": "yarn@1.22.22"`) |
| Node.js (pengembangan monorepo) | Tidak dapat dipastikan dari kode sumber untuk root repositori |
| Node.js (`eslint-plugin-react-hooks`) | `>=18` |
| Node.js (`react`, `react-reconciler`, dll.) | field `engines.node` bernilai `>=0.10.0` |
| Peer dependency `react-dom`, `react-reconciler`, `react-test-renderer`, `react-art`, `react-server-dom-webpack` | `react@^19.3.0` |
| Peer dependency `eslint-plugin-react-hooks` | `eslint` versi 3 sampai 10 |
| Ekstensi VS Code `react-forgive` | VS Code `^1.96.0` |
| Toolchain Rust | Ada `compiler/Cargo.toml` dan crate Rust, tetapi versi yang dibutuhkan tidak dapat dipastikan |

## Instalasi

### Memasang paket sebagai pengguna

Paket dipublikasikan ke NPM dengan nama sesuai folder di `packages/`. Contoh:

```bash
npm install react react-dom
```

Versi yang tercatat pada materi: `react@19.3.0` dan `react-dom@19.3.0` (bergantung pada `scheduler@^0.28.0`).

### Menyiapkan repositori untuk pengembangan

Root repositori memakai Yarn workspaces dan skrip `postinstall` (`node ./scripts/flow/createFlowConfigs.js`):

```bash
git clone https://github.com/react/react.git
cd react
yarn install
```

Subproyek `compiler/` memiliki `package.json` dan workspace tersendiri:

```bash
cd compiler
yarn install
```

## Cara Penggunaan

### Mengimpor API React

Contoh berikut hanya memakai nama ekspor yang tercantum di `packages/react/index.js`:

```js
import {useState, useEffect, Suspense, startTransition} from 'react';
```

Contoh lengkap merender aplikasi tidak dapat dipastikan dari materi yang tersedia. Untuk panduan penggunaan, lihat <https://react.dev/>.

### Perintah pengembangan (dari `package.json` root)

| Perintah | Fungsi |
| --- | --- |
| `yarn build` | Build semua release channel (`scripts/rollup/build-all-release-channels.js`) |
| `yarn build-for-devtools` | Build paket yang dibutuhkan DevTools (channel `experimental`) |
| `yarn test` | Menjalankan Jest lewat `scripts/jest/jest-cli.js` |
| `yarn test-stable` | Tes dengan `--release-channel=stable` |
| `yarn test-www` / `yarn test-classic` | Tes dengan channel `www-modern` / `www-classic` |
| `yarn test-build-devtools` | Tes DevTools terhadap hasil build |
| `yarn lint` | ESLint (`scripts/tasks/eslint.js`) |
| `yarn linc` | Lint pada file yang berubah |
| `yarn flow` / `yarn flow-ci` | Pemeriksaan tipe Flow |
| `yarn prettier` / `yarn prettier-all` / `yarn prettier-check` | Format kode dengan Prettier |
| `yarn extract-errors` | Mengekstrak kode pesan error |
| `yarn generate-changelog` | Membuat changelog |
| `yarn flags` | Utilitas feature flag (`scripts/flags/flags.js`) |
| `yarn download-build` | Mengunduh build eksperimental |

### React DevTools

Paket `react-devtools` menyediakan perintah CLI `react-devtools` (`bin.js`):

```bash
npx react-devtools
```

> Perintah `npx` di atas diturunkan dari field `bin` pada `package.json`, bukan dari dokumentasi resmi dalam materi.

### ESLint plugin untuk Hooks

`eslint-plugin-react-hooks@7.0.0` mengekspor aturan `rules-of-hooks` dan `exhaustive-deps` (ditambah aturan berbasis React Compiler). Konfigurasi yang tersedia: `recommended`, `recommended-latest`, serta versi `flat` untuk keduanya. Dalam konfigurasi dasar, `react-hooks/rules-of-hooks` bernilai `error` dan `react-hooks/exhaustive-deps` bernilai `warn`.

```js
// eslint.config.js (flat config), berdasarkan struktur ekspor plugin
import reactHooks from 'eslint-plugin-react-hooks';

export default [reactHooks.configs.flat.recommended];
```

### React Compiler (folder `compiler/`)

Skrip dari `compiler/package.json`:

```bash
yarn build       # build semua workspace
yarn test        # tes semua workspace
yarn snap        # snapshot testing (workspace babel-plugin-react-compiler)
yarn dev         # playground pengembangan
yarn eslint-docs # bangun dokumentasi ESLint
```

### React MCP Server (eksperimental)

`compiler/packages/react-mcp-server` (versi `0.0.0`) menyediakan server MCP dengan perintah `react-mcp-server` (`./dist/index.js`). Tool yang terdaftar di kode:

- `query-react-dev-docs`: mencari dokumentasi di react.dev
- `compile`: mengompilasi kode dengan React Compiler
- `review-react-runtime`: memverifikasi dampak perubahan performa
- `parse-react-component-tree`: membaca pohon komponen aplikasi React lewat Chrome yang berjalan dengan remote debugging di port 9222

```bash
cd compiler/packages/react-mcp-server
yarn build
yarn inspect   # npx @modelcontextprotocol/inspector node dist/index.js
```

### React Analyzer (`react-forgive`)

Server bahasa (LSP) yang memberi CodeLens "Optimized by React Compiler" pada fungsi yang berhasil dikompilasi. Aktif untuk `javascript`, `javascriptreact`, `typescript`, dan `typescriptreact`. Perintah ekstensi: `React Analyzer: Toggle on/off` (`react-forgive.toggleAll`).

## Arsitektur

```
react/
├── packages/        # Paket inti, renderer, DevTools, ESLint plugin, utilitas
├── compiler/        # React Compiler (TypeScript + crate Rust)
│   ├── packages/    # babel-plugin-react-compiler, snap, react-forgive, react-mcp-server, ...
│   ├── apps/        # playground (Next.js)
│   └── crates/      # react_compiler_* (Rust)
├── scripts/         # Build (rollup), tes (jest), lint, flow, rilis, benchmark, CI
├── flow-typed/      # Definisi tipe Flow
├── .claude/         # Instruksi dan skill untuk asisten AI
└── ReactVersions.js # Pengelolaan versi paket
```

Ringkasan peran folder:

- **`packages/react`, `react-dom`, `react-reconciler`, `scheduler`, `shared`**: inti pustaka dan kode bersama.
- **`packages/react-server`, `react-client`, `react-server-dom-*`**: infrastruktur React Server Components (Flight).
- **`packages/react-devtools-*`**: DevTools untuk berbagai lingkungan (standalone, inline, ekstensi browser).
- **`scripts/rollup`**: konfigurasi build bundel; **`scripts/jest`**: konfigurasi tes; **`scripts/error-codes`**: manajemen kode error.

## Metadata Paket

Root repositori (`package.json`): `private: true`, workspace `packages/*`, Yarn `1.22.22`. Dependensi berikut semuanya `devDependencies`.

| Alat | Versi |
| --- | --- |
| `@babel/core` | `^7.11.1` |
| `rollup` | `^3.29.5` |
| `jest` | `^30.4.1` |
| `eslint` | `^7.7.0` |
| `prettier` | `^3.3.3` |
| `flow-bin` | `^0.317.0` |
| `typescript` | `^5.4.3` |
| `google-closure-compiler` | `^20230206.0.0` |

Paket yang dipublikasikan (versi pada materi):

| Paket | Versi | Dependensi / peer dependency utama |
| --- | --- | --- |
| `react` | 19.3.0 | tidak ada dependensi runtime |
| `react-dom` | 19.3.0 | `scheduler@^0.28.0`; peer `react@^19.3.0` |
| `react-reconciler` | 0.34.0 | `scheduler@^0.28.0`; peer `react@^19.3.0` |
| `react-test-renderer` | 19.3.0 | `react-is@^19.3.0`, `scheduler@^0.28.0` |
| `react-art` | 19.3.0 | `art@^0.10.1`, `create-react-class@^15.6.2`, `scheduler@^0.28.0` |
| `react-is` | 19.3.0 | tidak ada |
| `scheduler` | 0.28.0 | tidak ada |
| `react-refresh` | 0.19.0 | tidak ada |
| `react-server-dom-webpack` | 19.3.0 | `acorn-loose`, `neo-async`, `webpack-sources`; peer `webpack@^5.59.0` |
| `use-sync-external-store` | 1.7.0 | peer `react` 16.8 sampai 19 |
| `use-subscription` | 1.13.0 | `use-sync-external-store@^1.5.0` |
| `eslint-plugin-react-hooks` | 7.0.0 | `@babel/core`, `@babel/parser`, `hermes-parser`, `zod`, `zod-validation-error` |
| `react-devtools` / `react-devtools-core` / `react-devtools-inline` | 8.0.0 | `electron@^39.8.10` (`react-devtools`), `ws@^7.5.11` (core) |

Paket `react-cache` bersifat privat (`2.0.0-alpha.0`).

## Panduan Kontribusi

Isi file panduan tidak tersedia dalam materi, tetapi struktur repositori memuat:

- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `MAINTAINERS`
- `packages/react-devtools/CONTRIBUTING.md` khusus DevTools
- `CLAUDE.md` dan `.claude/instructions.md` untuk asisten AI

Sebelum mengirim perubahan, skrip yang tersedia untuk memeriksa kode antara lain `yarn lint`, `yarn flow`, `yarn prettier`, dan `yarn test`. Dalam kode sumber, setiap file diberi header hak cipta Meta dan lisensi MIT (aturan ESLint kustom ada di `scripts/eslint-rules`, pemeriksaan lisensi di `scripts/ci/check_license.sh`).

Laporkan masalah di <https://github.com/react/react/issues>.

## Lisensi

MIT. Tercantum di field `license` pada `package.json` tiap paket dan di header sumber: *"This source code is licensed under the MIT license found in the LICENSE file in the root directory of this source tree."* Hak cipta: Meta Platforms, Inc. dan afiliasinya. Isi file `LICENSE` tidak disertakan dalam materi.

## Kontak

- Isu dan laporan bug: <https://github.com/react/react/issues>
- Situs resmi: <https://react.dev/>
- Penerbit ekstensi `react-forgive`: Meta
- Daftar pemelihara: lihat file `MAINTAINERS` (isinya tidak tersedia dalam materi)

---

*Catatan: materi sumber melebihi batas 150.000 karakter sehingga sebagian file tidak dianalisis. Fitur atau API yang tidak tercantum di atas bukan berarti tidak ada.*