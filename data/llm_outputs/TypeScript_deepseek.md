# TypeScript

Repositori ini berisi kompiler TypeScript dan language server, beserta ekstensi VS Code dan paket-paket JavaScript API terkait. Pengembangan utama dilakukan dalam bahasa Go.

## Deskripsi Proyek

Berdasarkan `AGENTS.md`, repositori ini berisi:

> This repository contains the TypeScript compiler and language server.

Direktori sumber utama yang tercantum:

- `tsc/internal` — berisi kode kompiler dan language server.
- `packages/vscode-typescript` — berisi ekstensi VS Code.
- `packages/typescript` — berisi sumber JavaScript API dan paket npm.
- `tools` — berisi tool repositori, generator, dan pipeline.

Paket `packages/typescript` mendeskripsikan dirinya sebagai:

> TypeScript is a language for application scale JavaScript development

## Prasyarat

Dari metadata paket dan file konfigurasi:

- **Node.js**: `>=22.18` (dari `package.json` root, field `engines.node`).
- **Go**: `go 1.27` (dari `go.work`, `tsc/go.mod`, dan `tools/go.mod`).
- **npm**: `11.21.1` (dari field `packageManager` dan `volta.npm`).
- **Node (Volta)**: `24.22.2` (dari field `volta.node`).

Paket `@typescript/typescript` sendiri mendeklarasikan `engines.node: >=16.20.0`, sedangkan paket `@typescript/repo` (root) mensyaratkan `>=22.18`.

## Instalasi

Dari `package.json` root, dependensi workspace dikelola dengan npm workspaces (`"workspaces": ["packages/*"]`). Perintah yang tersedia:

```sh
npm install
```

Tidak ada perintah instalasi lain yang dapat dipastikan dari materi yang diberikan.

## Cara Penggunaan

### Perintah build dan pengembangan (dari `package.json` root)

```sh
npm run build          # hereby build
npm run build:watch    # hereby build:watch
npm run test           # hereby test
npm run lint           # hereby lint
npm run format         # hereby format
npm run check:format   # hereby check:format
npm run generate       # hereby generate
npm run tidy           # hereby tidy
npm run extension:build # npm run -w packages/vscode-typescript build
npm run extension:watch # npm run -w packages/vscode-typescript watch
npm run setup-hooks    # node tools/scripts/link-hooks.mjs
```

### Perintah dari `AGENTS.md`

```sh
npx hereby build  # Build the tsc binary (not required for tests)
npx hereby test   # Run tests
npx hereby format # Format the code
npx hereby lint   # Run linters

# To run a specific compiler test:
go -C ./tsc test -run='TestLocal/<test name>' ./internal/testrunner

npx hereby --tasks   # See all available commands
```

Untuk fitur/pengujian TS API:

```sh
npx hereby validate --api # Also run the TypeScript API tests
```

### Menjalankan kompiler (`tsc`)

Dari `tsc/cmd/tsc/main.go`, binary `tsc` mendukung argumen khusus:

- `--lsp` — menjalankan language server.
- `--api` — menjalankan mode API.

Selain itu, argumen diteruskan ke `execute.CommandLine`.

### Paket npm `@typescript/typescript`

Dari `packages/typescript/package.json`, paket menyediakan binary:

```json
"bin": {
    "tsc": "./bin/tsc.js"
}
```

Paket ini mengekspor subpath antara lain `./sync`, `./async`, `./fs`, `./path`, `./proto`, `./wasm`, `./ast`, `./ast/is`, `./ast/factory`, `./ast/utils`, `./ast/scanner`, `./ast/visitor`, `./ast/clone`, dan `./vscode`. Skema JSON yang diekspor: `./schemas/tsconfig.schema.json`, `./schemas/jsconfig.schema.json`, `./schemas/contentmapper.schema.json`.

### Paket `@typescript/typescript-wasip1-wasm`

Dari `packages/typescript-wasip1-wasm/package.json` dan `src/index.ts`, paket ini mengekspor `wasmURL` yang menunjuk ke `../lib/tsc.wasm`. Deskripsi paket: "Experimental TypeScript support for wasip1/wasm".

## Fitur Utama

Berdasarkan struktur folder dan metadata yang tersedia:

- Kompiler TypeScript dan language server di `tsc/internal`.
- Mode language server (`--lsp`) dan mode API (`--api`) pada binary `tsc`.
- Ekstensi VS Code (`packages/vscode-typescript`) dengan nama tampilan **TypeScript 7** dan paket nightly `vscode-typescript-nightly` (**TypeScript 7 Nightly**).
- Paket JavaScript API dengan ekspor sinkron dan asinkron (`./sync`, `./async`), transport, fs, path, proto, serta modul AST (`./ast/*`).
- Build WebAssembly `wasip1/wasm` (`packages/typescript-wasip1-wasm`), ditandai `@experimental`.
- Tool repositori di `tools/cmd`: `checkmodpaths`, `import-localization`, `machotool`; generator `gen-preferences`, `gen-proto`.
- Pipeline Azure di `tools/pipelines` (build/publish TypeScript, build/publish VS Code extension, compliance, localization, release maintenance, bump VS Code TypeScript).

### Kontribusi VS Code Extension (dari `packages/vscode-typescript/package.json`)

Ekstensi berkontribusi pada perintah berikut (antara lain): `typescript.native-preview.enable`, `.disable`, `.restart`, `.output.focus`, `.reportIssue`, `.selectVersion`, `.goToSourceDefinition`, `.sortImports`, `.removeUnusedImports`, `.codeLens.showLocations`, serta perintah `dev.*` untuk profiling (runGC, saveHeapProfile, saveAllocProfile, startCPUProfile, stopCPUProfile) dan `initializeAPIConnection.ui`.

## Panduan Kontribusi

Dari `AGENTS.md`:

> Consult the section "Contributing to TypeScript (for Agents)" of CONTRIBUTING.md before doing any work.

Panduan yang tercantum dalam `AGENTS.md`:

- Pengembangan kompiler sebagian besar di `tsc/internal`; perilaku diuji lewat compiler test.
- Gunakan `hereby` untuk build, test, dan tugas lain (`npx hereby --tasks`).
- Untuk bug/fitur baru, tambahkan minimal satu test case lebih dahulu.
- Proyek ini utamakan snapshot/baseline/golden test; test kompiler ditulis di `tsc/testdata/tests/cases/compiler/` dalam format `.ts`/`.tsx` dengan direktif seperti `// @target:`, `// @module:`, `// @moduleResolution:`, `// @strict:`, `// @checkJs:`, `// @filename:`.
- Hasil test ditulis ke `tsc/testdata/baselines/local`; bandingkan dengan `tsc/testdata/baselines/reference`.
- Perintah `npx hereby baseline-accept` memperbarui baseline.
- Untuk test konkurensi Go, gunakan `testing/synctest` alih-alih sleep/polling wall-clock.
- Jangan menambah/mengubah dependensi tanpa diminta.
- Jangan menghapus debug assertion atau panic call.
- Jangan gunakan perintah `timeout` saat menjalankan test.
- Jangan merangkum perubahan pada file markdown di repo (`tsc/CHANGES.md` adalah artefak historis migrasi 6.0 ke 7.0; `CONTRIBUTING.md` hanya mendokumentasikan instruksi build tingkat tinggi).

Test juga dapat dijalankan melalui `packages/typescript/package.json`:

```sh
npm run test:only
npm run test:browser-smoke:only
npm run generate
npm run generate:ast
npm run generate:encoder
npm run generate:sync
```

## Lisensi

Dari `package.json` root dan `packages/typescript/package.json`, lisensi yang dideklarasikan adalah **Apache-2.0**. File `LICENSE.txt` dan `tsc/LICENSE` berisi teks Apache License Version 2.0. File `NOTICE.txt` mencantumkan materi pihak ketiga (antara lain DefinitelyTyped, Unicode, DOM/W3C, Web Background Synchronization, WebGL, serta dependensi Go seperti `github.com/zeebo/xxh3`, `golang.org/x/sync`, `golang.org/x/sys`, `golang.org/x/term`, `golang.org/x/text`, `github.com/klauspost/cpuid/v2`, `github.com/Microsoft/go-winio`, `github.com/mackerelio/go-osstat`, `parcel-bundler/watcher`).

## Kontak / Penulis

Dari metadata paket:

- Author: `Microsoft Corp.`
- Homepage: `https://www.typescriptlang.org/`
- Repository: `https://github.com/microsoft/TypeScript.git`
- Bugs: `https://github.com/microsoft/TypeScript/issues`

Dukungan (dari `SUPPORT.md`): gunakan GitHub issues; untuk pertanyaan, lihat label `typescript` di Stack Overflow atau channel `#typescript` di Discord.

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada badge yang terlihat pada materi yang diberikan).

## Metadata Paket

### Root (`@typescript/repo`)

- Nama: `@typescript/repo`
- Versi: `0.0.0`
- Private: `true`
- Lisensi: `Apache-2.0`
- Workspaces: `packages/*`
- Node: `>=22.18`
- Package manager: `npm@11.21.1`

Dependensi pengembangan (devDependencies) yang tercantum antara lain: `@dprint/json`, `@dprint/typescript`, `@eslint/js`, `@jakebailey/dprint-plugin-gofumpt`, `@typescript-eslint/type-utils`, `@typescript-eslint/utils`, `@typescript/native` (`file:./packages/typescript`), `@types/node`, `@unicode/unicode-15.1.0`, `adm-zip`, `binaryen`, `chokidar`, `dprint`, `dprint-plugin-yaml`, `eslint`, `eslint-plugin-regexp`, `globals`, `hereby`, `tar`, `tinyexec`, `typescript`, `typescript-eslint`.

### `@typescript/typescript`

- Nama: `@typescript/typescript`
- Versi: `7.1.0`
- Private: `true`
- Lisensi: `Apache-2.0`
- Node: `>=16.20.0`
- Tipe: `module`
- DevDependencies: `@types/node`, `playwright`, `tinybench`, `vscode-jsonrpc`

### `@typescript/typescript-wasip1-wasm`

- Nama: `@typescript/typescript-wasip1-wasm`
- Versi: `0.0.0`
- Lisensi: `Apache-2.0`
- Deskripsi: "Experimental TypeScript support for wasip1/wasm"

### `native-preview` (VS Code extension)

- Nama: `native-preview`
- Display name: `TypeScript 7`
- Publisher: `TypeScriptTeam`
- Versi: `1.0.2`
- Private: `true`
- Engine VS Code: `^1.126.0`
- Main: `./dist/extension.bundle.js`

### `vscode-typescript-nightly`

- Nama: `vscode-typescript-nightly`
- Display name: `TypeScript 7 Nightly`
- Publisher: `TypeScriptTeam`
- Versi: `0.0.0`
- Engine VS Code: `^1.126.0`

### Modul Go

- `tsc/go.mod`: module `github.com/microsoft/TypeScript/tsc`, `go 1.27`. Dependensi langsung antara lain `github.com/Microsoft/go-winio`, `github.com/google/go-cmp`, `github.com/klauspost/compress`, `github.com/mackerelio/go-osstat`, `github.com/peter-evans/patience`, `github.com/zeebo/xxh3`, `golang.org/x/sync`, `golang.org/x/sys`, `golang.org/x/term`, `golang.org/x/text`, `gotest.tools/v3`.
- `tools/go.mod`: module `github.com/microsoft/TypeScript/tools`, `go 1.27`. Dependensi langsung antara lain `github.com/anchore/quill`, `github.com/blacktop/go-macho`, `github.com/golangci/plugin-module-register`, `golang.org/x/mod`, `golang.org/x/tools`, `gotest.tools/v3`.

## Arsitektur

Struktur folder tingkat atas:

- `.devcontainer/` — konfigurasi dev container (`devcontainer.json`).
- `packages/` — workspace npm:
  - `typescript/` — JavaScript API dan paket npm (`enums`, `eslint`, `lib`, `schemas`, `scripts`, `src`, plus konfigurasi `tsconfig.*`).
  - `typescript-wasip1-wasm/` — build wasm `wasip1` (`src`, `tsconfig.json`).
  - `vscode-typescript/` — ekstensi VS Code (`l10n`, `src`, `LICENSE`, `package.nls.json`).
  - `vscode-typescript-nightly/` — paket nightly ekstensi (`LICENSE`, `package.nls.json`).
- `tools/` — tool dan pipeline Go:
  - `cmd/` — `checkmodpaths`, `import-localization`, `machotool`.
  - `customlint/` — kumpulan linter kustom Go (mis. `bitclear.go`, `casebody.go`, `forbidparentaccess.go`, `shadow.go`, `unexportedapi.go`, `unsafesafety.go`, dll.).
  - `gen-preferences/`, `gen-proto/` — generator kode Go.
  - `hooks/` — `post-checkout`, `pre-commit`.
  - `pipelines/` — definisi Azure Pipelines dan `steps/`.
  - `scripts/` — skrip Node (mis. `configure-release.mjs`, `link-hooks.mjs`, `release-maintenance.mjs`, `validate-pr-build.mjs`) serta subdirektori `gen`, `lsp`, `tsc`, `wasm`.
  - `signing/` — `NuGet.config`, `Sign.csproj`.
  - `go.mod`, `go.sum`, `LICENSE`, `LocProject.json`, `userPreferences.schema.json`.
- `tsc/` — kompiler dan language server Go:
  - `cmd/tsc/` — entrypoint binary `tsc`.
  - `internal/` — paket internal seperti `api`, `ast`, `binder`, `checker`, `compiler`, `core`, `diagnostics`, `execute`, `format`, `fourslash`, `fswatch`, `jsnum`, `json`, `jsonrpc`, `locale`, `ls`, `lsp`, `module`, `modulespecifiers`, `parser`, `printer`, `project`, `scanner`, `sourcemap`, `testrunner`, `testutil`, `transformers`, `transpile`, `tsoptions`, `tspath`, `vfs`, dll.
  - `testdata/` — `baselines`, `apiDecisions.md`, `apiDiff.txt`, `promotedTestCollisions.txt`, `submoduleAccepted.txt`, `submoduleTriaged.txt`.
  - `CHANGES.md`, `go.mod`, `go.sum`, `LICENSE`.
- File root: `AGENTS.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `eslint.config.mjs`, `go.work`, `Herebyfile.mjs`, `LICENSE.txt`, `NOTICE.txt`, `package-lock.json`, `package.json`, `SECURITY.md`, `SUPPORT.md`.

`go.work` mendefinisikan workspace Go dengan `./tools` dan `./tsc`.

## Keamanan

Dari `SECURITY.md`: laporan kerentanan keamanan harus dikirim ke Microsoft Security Response Center (MSRC) melalui `https://msrc.microsoft.com/create-report`, bukan melalui GitHub issues publik. Crash, stack overflow, performa nonlinear, dan hang umumnya tidak dianggap kerentanan kecuali menyebabkan eksekusi kode arbitrer.

## Informasi yang Tidak Dapat Dipastikan

- Tidak ada badge yang tercantum dalam materi.
- Tidak ada instruksi instalasi end-user (mis. via `npm install typescript`) yang eksplisit dalam materi yang diberikan.
- Tidak ada versi rilis publik atau changelog aktif yang dapat dipastikan ( `tsc/CHANGES.md` disebut sebagai artefak historis migrasi 6.0 ke 7.0).
- Tidak ada contoh kode penggunaan API yang ditampilkan dalam materi yang diberikan.