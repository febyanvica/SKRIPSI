# React

Repositori monorepo untuk React — sebuah library JavaScript untuk membangun antarmuka pengguna. Repositori ini berisi kode sumber untuk paket `react` dan berbagai paket terkait (renderer, alat pengembangan, compiler, dan lainnya) yang dikelola sebagai workspaces NPM/Yarn.

## Deskripsi Proyek

Berdasarkan metadata paket yang tersedia:

- Paket `react` dideskripsikan sebagai *"React is a JavaScript library for building user interfaces."* (`packages/react/package.json`).
- Paket `react-dom` dideskripsikan sebagai *"React package for working with the DOM."* (`packages/react-dom/package.json`).
- Paket `scheduler` dideskripsikan sebagai *"Cooperative scheduler for the browser environment."* (`packages/scheduler/package.json`).
- Paket `react-test-renderer` dideskripsikan sebagai *"React package for snapshot testing."* (`packages/react-test-renderer/package.json`).
- Paket `react-reconciler` dideskripsikan sebagai *"React package for creating custom renderers."* (`packages/react-reconciler/package.json`).
- Paket `react-is` dideskripsikan sebagai *"Brand checking of React Elements."* (`packages/react-is/package.json`).
- Repositori ini juga memuat sub-proyek `compiler` yang berisi paket-paket terkait React Compiler (mis. `babel-plugin-react-compiler`, `react-compiler-runtime`, `react-forgive`, `react-mcp-server`), sebagaimana terlihat pada struktur folder dan `compiler/package.json`.

Tujuan umum dan fitur tingkat tinggi di luar yang tercantum pada metadata paket **tidak dapat dipastikan dari kode sumber** yang diberikan.

## Struktur Repositori (Arsitektur)

Berdasarkan struktur folder yang diberikan, repositori terdiri atas:

- `packages/` — kumpulan paket workspace (didefinisikan sebagai `"workspaces": ["packages/*"]` pada `package.json` root). Contoh paket: `react`, `react-dom`, `react-dom-bindings`, `scheduler`, `react-is`, `react-reconciler`, `react-test-renderer`, `react-art`, `react-cache`, `react-client`, `react-debug-tools`, `react-devtools*`, `react-markup`, `react-native-renderer`, `react-noop-renderer`, `react-refresh`, `react-server`, `react-server-dom-*`, `react-suspense-test-utils`, `use-subscription`, `use-sync-external-store`, `eslint-plugin-react-hooks`, `internal-test-utils`, `jest-react`, `dom-event-testing-library`, dan lainnya.
- `compiler/` — workspace terpisah dengan `packages/` (mis. `babel-plugin-react-compiler`, `react-compiler-runtime`, `react-compiler-healthcheck`, `react-forgive`, `react-mcp-server`, `snap`, `make-read-only-util`), `crates/` (komponen Rust seperti `react_compiler`, `react_compiler_ast`, `react_compiler_diagnostics`, `react_compiler_hir`, `react_compiler_inference`, `react_compiler_lowering`, `react_compiler_optimization`, `react_compiler_reactive_scopes`, `react_compiler_ssa`, `react_compiler_typeinference`, `react_compiler_utils`, `react_compiler_validation`), serta `apps/playground`.
- `scripts/` — skrip build, rilis, lint, prettier, jest, rollup, bench, error-codes, flow, dan tasks.
- `flow-typed/` — definisi tipe Flow untuk lingkungan dan paket NPM.
- Berkas konfigurasi tingkat root: `package.json`, `babel.config.js`, `babel.config-ts.js`, `babel.config-react-compiler.js`, `ReactVersions.js`, `flow-typed.config.json`, `react.code-workspace`, serta dokumen seperti `CHANGELOG.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `LICENSE`, `MAINTAINERS`, `SECURITY.md`, dan `CLAUDE.md`.

## Instalasi

Prasyarat yang dapat dipastikan dari metadata:

- Manajer paket: `"packageManager": "yarn@1.22.22"` (pada `package.json` root dan `compiler/package.json`).
- Untuk paket `react`: `"engines": { "node": ">=0.10.0" }` (`packages/react/package.json`).
- Untuk `eslint-plugin-react-hooks`: `"engines": { "node": ">=18" }` (`packages/eslint-plugin-react-hooks/package.json`).

Langkah instalasi yang tercatat secara eksplisit:

- Terdapat skrip `postinstall` di root: `"postinstall": "node ./scripts/flow/createFlowConfigs.js"` (`package.json`).
- Terdapat skrip `flow-typed-install`: `"flow-typed-install": "yarn flow-typed install --skip --skipFlowRestart --ignore-deps=dev"` (`package.json`).

Perintah instalasi spesifik (mis. `yarn install`) tidak tertulis eksplisit sebagai skrip, sehingga **tidak dapat dipastikan dari kode sumber**.

## Cara Penggunaan

### Skrip yang tersedia di root (`package.json`)

Skrip-skrip berikut tercantum secara eksplisit:

- `build` — `node ./scripts/rollup/build-all-release-channels.js`
- `build-for-devtools` — `cross-env yarn build react/index,react/jsx,react/compiler-runtime,react-dom/index,react-dom/client,react-dom/unstable_testing,react-dom/test-utils,react-is,react-debug-tools,scheduler,react-test-renderer,react-refresh,react-art --type=NODE --release-channel=experimental`
- `build-for-flight-dev` / `build-for-flight-prod` — membangun paket terkait Flight dengan `RELEASE_CHANNEL=experimental`
- `build-for-vt-dev` — membangun paket terkait VT dengan `RELEASE_CHANNEL=experimental`
- `linc` — `node ./scripts/tasks/linc.js`
- `lint` — `node ./scripts/tasks/eslint.js`
- `lint-build` — `node ./scripts/rollup/validate/index.js`
- `extract-errors` — `node scripts/error-codes/extract-errors.js`
- `test` — `node ./scripts/jest/jest-cli.js`
- `test-stable`, `test-www`, `test-classic`, `test-build-devtools` — varian `jest-cli.js` dengan `--release-channel` atau `--project` tertentu
- `flow`, `flow-ci` — `node ./scripts/tasks/flow.js` dan `node ./scripts/tasks/flow-ci.js`
- `prettier`, `prettier-all`, `prettier-check` — `node ./scripts/prettier/index.js` dengan mode berbeda
- `version-check` — `node ./scripts/tasks/version-check.js`
- `download-build`, `download-build-for-head` — `node ./scripts/release/download-experimental-build.js`
- `check-release-dependencies` — `node ./scripts/release/check-release-dependencies`
- `generate-inline-fizz-runtime` — `node ./scripts/rollup/generate-inline-fizz-runtime.js`
- `generate-changelog` — `node ./scripts/tasks/generate-changelog/index.js`
- `flags` — `node ./scripts/flags/flags.js`
- `build-for-devtools-dev` / `build-for-devtools-prod` — varian `build-for-devtools` dengan `--type=NODE_DEV`/`NODE_PROD`
- `download-build-in-codesandbox-ci` — menjalankan `yarn build --type=node ...` untuk sejumlah entri paket tertentu.

Skrip `publish-prereleases` mencetak pesan bahwa perintah tersebut telah *deprecated* dan merujuk ke `https://github.com/react/react/tree/main/scripts/release#trigger-an-automated-prerelease`.

### Skrip di `compiler/package.json`

- `copyright` — `node scripts/copyright.js`
- `hash` — `scripts/hash.sh`
- `start` — `yarn workspace playground run start`
- `next` — `yarn workspace playground run dev`
- `build` — `yarn workspaces run build`
- `dev` — `cd apps/playground && yarn dev`
- `test` — `yarn workspaces run test`
- `snap` — `yarn workspace babel-plugin-react-compiler run snap`
- `snap:build` — `yarn workspace snap run build`
- `npm:publish` — `node scripts/release/publish`
- `eslint-docs` — `yarn workspace babel-plugin-react-compiler build && node scripts/build-eslint-docs.js`

### Penggunaan paket `react`

Berkas `packages/react/index.js` mengekspor sejumlah API, antara lain (sesuai yang tercantum):

- Komponen/tipe: `Children`, `Component`, `Fragment`, `Profiler`, `PureComponent`, `StrictMode`, `Suspense`, `cloneElement`, `createContext`, `createElement`, `createRef`, `forwardRef`, `isValidElement`, `lazy`, `memo`.
- Hooks: `use`, `useId`, `useCallback`, `useContext`, `useDebugValue`, `useDeferredValue`, `useEffect`, `useEffectEvent`, `useImperativeHandle`, `useInsertionEffect`, `useLayoutEffect`, `useMemo`, `useOptimistic`, `useSyncExternalStore`, `useReducer`, `useRef`, `useState`, `useTransition`, `useActionState`.
- Lainnya: `cache`, `cacheSignal`, `startTransition`, `addTransitionType`, `version`, `Activity`, `ViewTransition`, `unstable_Scope`, `unstable_SuspenseList`, `unstable_TracingMarker`, `unstable_LegacyHidden`, `unstable_getCacheForType`, `unstable_useCacheRefresh`, `__CLIENT_INTERNALS_DO_NOT_USE_OR_WARN_USERS_THEY_CANNOT_UPGRADE`, `__COMPILER_RUNTIME`.

Tipe Flow yang diekspor: `ElementType`, `Element`, `MixedElement`, `Key`, `Node`, `Context`, `Portal`, `RefSetter`, `ElementProps`, `ElementConfig`, `ElementRef`, `ChildrenArray`.

Contoh kode penggunaan tidak disertakan dalam materi, sehingga **tidak dapat dipastikan dari kode sumber**.

## Fitur Utama (berdasarkan materi yang tersedia)

- Monorepo dengan workspaces NPM (`packages/*`) dan manajer paket Yarn 1.22.22.
- Paket inti `react` versi `19.3.0` dengan entry point yang mendukung kondisi `react-server` (lihat `exports` pada `packages/react/package.json`).
- Paket `react-dom` versi `19.3.0` dengan ekspor terpisah untuk `client`, `server` (browser/bun/edge/node), `static`, `profiling`, `test-utils`, `unstable_testing`, dan `unstable_server-external-runtime` (lihat `exports` pada `packages/react-dom/package.json`).
- Kumpulan paket `react-server-dom-*` (esm, parcel, turbopack, unbundled, webpack, fb) untuk integrasi React Server Components dengan berbagai bundler (lihat struktur folder dan package.json terkait).
- `scheduler` versi `0.28.0`.
- `react-is` versi `19.3.0`, `react-test-renderer` versi `19.3.0`, `react-reconciler` versi `0.34.0`, `react-markup` versi `19.3.0`, `react-refresh` versi `0.19.0`, `react-devtools` dan `react-devtools-core` versi `8.0.0`, `use-sync-external-store` versi `1.7.0`, `use-subscription` versi `1.13.0`, `jest-react` versi `0.17.0`.
- `eslint-plugin-react-hooks` versi `7.0.0` dengan aturan `rules-of-hooks`, `exhaustive-deps`, serta aturan tambahan yang diekspor dari `src/shared/ReactCompiler` (lihat `packages/eslint-plugin-react-hooks/src/index.ts`).
- Sub-proyek `compiler` dengan paket `babel-plugin-react-compiler`, `react-compiler-runtime`, `react-compiler-healthcheck`, `react-forgive` (ekstensi VS Code "React Analyzer"), `react-mcp-server` (MCP server eksperimental), `snap` (CLI snapshot testing), dan `make-read-only-util`.
- Komponen Rust di `compiler/crates/` (mis. `react_compiler`, `react_compiler_ast`, `react_compiler_diagnostics`, `react_compiler_hir`, `react_compiler_inference`, `react_compiler_lowering`, `react_compiler_optimization`, `react_compiler_reactive_scopes`, `react_compiler_ssa`, `react_compiler_typeinference`, `react_compiler_utils`, `react_compiler_validation`).
- Perkakas pengembangan: konfigurasi Jest (`scripts/jest/*`), Rollup (`scripts/rollup/*`), ESLint (`scripts/eslint/*`, `scripts/eslint-rules/*`), Prettier (`scripts/prettier/index.js`), Flow (`scripts/flow/*`), benchmark (`scripts/bench/*`), serta skrip rilis (`scripts/release/*`).

## Prasyarat

- Yarn `1.22.22` (dinyatakan sebagai `packageManager` pada `package.json` root dan `compiler/package.json`).
- Node.js `>=0.10.0` untuk paket `react`, `react-dom`, `react-reconciler`, `react-server-dom-esm`, `react-server-dom-parcel`, `react-server-dom-turbopack`, `react-server-dom-unbundled`, `react-server-dom-webpack`, `react-debug-tools`, `react-refresh`, `react-client`, `react-server`, `react-flight-server-fb` (berdasarkan field `engines` pada package.json terkait).
- Node.js `>=18` untuk `eslint-plugin-react-hooks`.
- VS Code `^1.96.0` untuk ekstensi `react-forgive` (`compiler/packages/react-forgive/package.json`).
- Versi runtime/sistem lain yang diperlukan tidak dapat dipastikan dari kode sumber.

## Panduan Kontribusi

Materi menyertakan berkas `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md` di root repositori, serta `packages/react-devtools/CONTRIBUTING.md`. Namun isi berkas-berkas tersebut tidak disertakan dalam materi, sehingga panduan kontribusi rinci **tidak dapat dipastikan dari kode sumber**.

Skrip terkait pemeriksaan kualitas kode yang tersedia di root antara lain: `lint`, `lint-build`, `prettier`, `prettier-all`, `prettier-check`, `flow`, `flow-ci`, `version-check`, `test` (beserta variannya). Skrip `lint` menggunakan `node ./scripts/tasks/eslint.js`, dan `scripts/eslint/index.js` mendukung opsi `onlyChanged` serta mode `fix`.

Terdapat juga `.claude/instructions.md` dan `.claude/settings.json` di root serta di `compiler/.claude/`, tetapi isinya tidak disertakan dalam materi.

## Lisensi

Semua paket yang metadata-nya diberikan mencantumkan `"license": "MIT"` (mis. `packages/react/package.json`, `packages/react-dom/package.json`, `packages/react-is/package.json`, `packages/react-art/package.json`, `packages/react-markup/package.json`, `packages/scheduler/package.json`, `packages/react-test-renderer/package.json`, `packages/react-reconciler/package.json`, `packages/react-refresh/package.json`, `packages/react-devtools/package.json`, `packages/react-devtools-core/package.json`, `packages/react-devtools-inline/package.json`, `packages/react-devtools-cdt-mcp/package.json`, `packages/eslint-plugin-react-hooks/package.json`, `packages/use-subscription/package.json`, `packages/use-sync-external-store/package.json`, `packages/jest-react/package.json`, `packages/react-server-dom-*`, serta paket-paket di `compiler/`).

Berkas `LICENSE` berada di root repositori dan disebutkan dalam field `files` beberapa paket. Teks lengkap lisensi tidak disertakan dalam materi.

## Kontak / Penulis

- Repositori: `https://github.com/react/react.git` (dinyatakan pada `compiler/package.json` dan field `repository` berbagai paket).
- Laporan bug: `https://github.com/react/react/issues` (field `bugs` pada banyak package.json).
- Homepage: `https://react.dev/` (field `homepage` pada banyak package.json; satu paket `react-server-dom-parcel` mencantumkan `https://reactjs.org/`).
- Hak cipta: `Copyright (c) Meta Platforms, Inc. and affiliates.` (header pada berkas sumber).
- Berkas `MAINTAINERS` dan `SECURITY.md` ada di root, tetapi isinya tidak disertakan dalam materi.
- Alamat surel/penulis individual **tidak dapat dipastikan dari kode sumber**.

## Badges

Materi yang diberikan tidak memuat URL badge (mis. badge CI, coverage, versi NPM), sehingga badge **tidak dapat dipastikan dari kode sumber**.

## Metadata Paket

### Root `package.json`

- `private: true`
- `workspaces: ["packages/*"]`
- `packageManager: "yarn@1.22.22"`
- `jest.testRegex: "/scripts/jest/dont-run-jest-directly\\.js$"`
- `resolutions`: `"**/isomorphic-fetch/node-fetch": "^2.6.7"`, `"**/sockjs/uuid": "^11.1.1"`, `"react-is": "npm:react-is"`.
- `devDependencies` mencakup banyak paket Babel, Rollup, ESLint, Jest, Flow, TypeScript, Prettier, dan lainnya — daftar lengkapnya dapat dilihat pada `package.json`. Sebagian di antaranya: `@babel/core ^7.11.1`, `@babel/preset-env ^7.26.9`, `@babel/preset-flow ^7.10.4`, `@babel/preset-react ^7.23.3`, `@babel/preset-typescript ^7.26.0`, `eslint ^7.7.0`, `flow-bin ^0.317.0`, `jest ^30.4.1`, `prettier ^3.3.3`, `rollup ^3.29.5`, `typescript ^5.4.3`, `tsup ^8.4.0`, `hermes-parser ^0.36.1`, `google-closure-compiler ^20230206.0.0`, dan lain-lain.

### `compiler/package.json`

- `private: true`
- `workspaces.packages: ["packages/*"]`
- `repository`: `git+https://github.com/react/react.git`
- `dependencies`: `fs-extra ^4.0.2`, `react-is 0.0.0-experimental-4beb1fd8-20241118`
- `devDependencies` mencakup `@babel/types ^7.26.0`, `@tsconfig/strictest ^2.0.5`, `concurrently ^7.4.0`, `esbuild ^0.25.0`, `folder-hash ^4.0.4`, `npm-dts ^1.3.13`, `object-assign ^4.1.1`, `ora 5.4.1`, `prettier ^3.3.3`, `prettier-plugin-hermes-parser ^0.26.0`, `prompt-promise ^1.0.3`, `rimraf ^6.0.1`, `to-fast-properties ^2.0.0`, `tsup ^8.4.0`, `typescript ^5.4.3`, `wait-on ^7.2.0`, `yargs ^17.7.2`
- `resolutions`: `"@babel/types": "7.26.3"`
- `packageManager: "yarn@1.22.22"`

### Ringkasan paket utama (nama, versi, deskripsi)

| Paket | Versi | Deskripsi |
|---|---|---|
| `react` | 19.3.0 | React is a JavaScript library for building user interfaces. |
| `react-dom` | 19.3.0 | React package for working with the DOM. |
| `react-is` | 19.3.0 | Brand checking of React Elements. |
| `react-art` | 19.3.0 | React ART is a JavaScript library for drawing vector graphics using React... |
| `react-markup` | 19.3.0 | React package generating embedded markup such as e-mails with support for Server Components. |
| `react-reconciler` | 0.34.0 | React package for creating custom renderers. |
| `react-test-renderer` | 19.3.0 | React package for snapshot testing. |
| `scheduler` | 0.28.0 | Cooperative scheduler for the browser environment. |
| `react-refresh` | 0.19.0 | (deskripsi sama dengan `react`) |
| `react-debug-tools` | 0.16.0 | React package for debugging React trees. |
| `react-devtools` | 8.0.0 | Use react-devtools outside of the browser |
| `react-devtools-core` | 8.0.0 | Use react-devtools outside of the browser |
| `react-devtools-inline` | 8.0.0 | Embed react-devtools within a website |
| `react-devtools-cdt-mcp` | 0.1.0 | Browser library that registers React inspection and profiling tools with chrome-devtools-mcp |
| `react-noop-renderer` | 16.0.0 | React package for testing the Fiber, Fizz and Flight reconcilers. |
| `react-cache` | 2.0.0-alpha.0 | A basic cache for React applications |
| `react-client` | 0.1.0 | React package for consuming streaming models. |
| `react-server` | 0.1.0 | React package for creating custom streaming server renderers. |
| `react-server-dom-esm` | 19.3.0 | React Server Components bindings for DOM using ESM... |
| `react-server-dom-parcel` | 19.3.0 | React Server Components bindings for DOM using Parcel... |
| `react-server-dom-turbopack` | 19.3.0 | React Server Components bindings for DOM using Turbopack... |
| `react-server-dom-unbundled` | 0.0.0 | React Server Components bindings for DOM using Node.js. This only exists for internal testing. |
| `react-server-dom-webpack` | 19.3.0 | React Server Components bindings for DOM using Webpack... |
| `react-flight-server-fb` | 19.3.0 | React Server Components bindings for DOM using Meta's internal bundler... |
| `react-server-dom-fb` | 0.1.0 | (tidak ada deskripsi pada package.json) |
| `react-suspense-test-utils` | 0.1.0 | (tidak ada deskripsi pada package.json) |
| `use-sync-external-store` | 1.7.0 | Backwards compatible shim for React's useSyncExternalStore... |
| `use-subscription` | 1.13.0 | Reusable hooks |
| `jest-react` | 0.17.0 | Jest matchers and utilities for testing React components. |
| `eslint-plugin-react-hooks` | 7.0.0 | ESLint rules for React Hooks |
| `react-native-renderer` | 16.0.0 | (tidak ada deskripsi pada package.json) |
| `react-devtools-facade` | 0.0.0 | Building blocks for querying React runtime state |
| `react-devtools-shared` | 0.0.0 | (privat) |
| `react-devtools-shell` | 0.0.0 | (privat) |
| `react-devtools-extensions` | 0.0.0 | (privat) |
| `react-devtools-fusebox` | 0.0.0 | (privat) |
| `react-dom-bindings` | 19.3.0 | React implementation details for react-dom. |
| `dom-event-testing-library` | 0.0.0 | (privat) |
| `internal-test-utils` | 0.0.0 | (privat) |
| `shared` | 0.0.0 | (privat) |

### Paket di `compiler/`

| Paket | Versi | Deskripsi |
|---|---|---|
| `playground` | 0.1.0 | (privat) |
| `snap` | 0.0.1 | Snapshot testing CLI tool |
| `react-forgive` | 0.0.0 | React LSP (displayName: "React Analyzer") |
| `react-forgive-client` | 0.0.0 | Experimental LSP client |
| `react-forgive-server` | 0.0.0 | Experimental LSP server |
| `react-mcp-server` | 0.0.0 | React MCP Server (experimental) |
| `make-read-only-util` | 0.0.1 | (tidak ada deskripsi) |

Daftar dependensi lengkap setiap paket dapat dilihat pada berkas `package.json` masing-masing paket dalam materi yang diberikan.

---

*Catatan: README ini disusun hanya berdasarkan informasi yang dapat dipastikan dari struktur folder, kode sumber, dan metadata paket yang disertakan. Bagian seperti isi `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `MAINTAINERS`, badge, dan alamat kontak individual tidak dapat dipastikan dari materi yang diberikan dan karenanya tidak disertakan atau ditandai demikian.*