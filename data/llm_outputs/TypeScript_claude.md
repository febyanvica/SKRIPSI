# TypeScript (Native / TypeScript 7)

![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Go](https://img.shields.io/badge/Go-1.27-00ADD8)
![Node](https://img.shields.io/badge/Node.js-%3E%3D22.18-339933)
![Package](https://img.shields.io/badge/%40typescript%2Ftypescript-7.1.0-informational)

Repositori ini berisi compiler dan *language server* TypeScript yang ditulis terutama dalam bahasa **Go**, beserta paket JavaScript/npm (API), ekstensi VS Code, dan berbagai perangkat bantu (generator, linter kustom, pipeline CI/CD) yang menyertainya.

> Deskripsi paket `@typescript/typescript`: *"TypeScript is a language for application scale JavaScript development"*.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Arsitektur](#arsitektur)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Perintah Pengembangan](#perintah-pengembangan)
- [Metadata Paket](#metadata-paket)
- [Perangkat Bantu (`tools`)](#perangkat-bantu-tools)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Keamanan](#keamanan)
- [Dukungan dan Kontak](#dukungan-dan-kontak)
- [Lisensi](#lisensi)
- [Batasan Materi Sumber](#batasan-materi-sumber)

## Fitur Utama

- **Compiler `tsc` berbasis Go.** Titik masuk `tsc/cmd/tsc/main.go` menjalankan antarmuka baris perintah melalui `execute.CommandLine`, dengan penanganan sinyal `SIGINT`/`SIGTERM` (sinyal pertama meminta pembatalan dan menunggu pembersihan, termasuk penulisan profil; sinyal kedua menghentikan proses tanpa menunggu).
- **Language server.** Dijalankan dengan flag `--lsp`.
- **API server.** Dijalankan dengan flag `--api`.
- **Paket npm API JavaScript** (`@typescript/typescript`) dengan subpath ekspor `sync`, `async`, `ast`, `fs`, `path`, `proto`, `wasm`, dan `vscode`.
- **Dukungan eksperimental `wasip1/wasm`** melalui paket `@typescript/typescript-wasip1-wasm`.
- **Ekstensi VS Code "TypeScript 7"** (dan varian *Nightly*), diaktifkan untuk bahasa JavaScript, JavaScript React, TypeScript, dan TypeScript React.
- **Skema konfigurasi** yang dikirim bersama paket: `tsconfig.schema.json`, `jsconfig.schema.json`, dan `contentmapper.schema.json`.
- **Pembuatan kode (code generation)** untuk AST TypeScript, *encoder*, protokol API, dan preferensi pengguna.
- **Linter Go kustom** (`tools/customlint`) dan pipeline build/publish/lokalisasi.

## Arsitektur

Struktur utama repositori (disederhanakan dari struktur folder yang diberikan):

```
.
├── tsc/                          # Modul Go: compiler & language server
│   ├── cmd/tsc/                  # Titik masuk CLI (main.go)
│   ├── internal/                 # Implementasi (parser, binder, checker, compiler, ls, lsp, api, ...)
│   └── testdata/                 # Baseline & data uji
├── tools/                        # Modul Go: alat repositori, generator, pipeline
│   ├── cmd/                      # checkmodpaths, import-localization, machotool
│   ├── customlint/               # Aturan lint kustom
│   ├── gen-preferences/          # Generator preferensi (dari userPreferences.schema.json)
│   ├── gen-proto/                # Generator tipe TypeScript untuk protokol API
│   ├── hooks/                    # Git hook (pre-commit, post-checkout)
│   ├── pipelines/                # Definisi pipeline Azure
│   ├── scripts/                  # Skrip .mjs / generator
│   └── signing/                  # Konfigurasi penandatanganan
├── packages/                     # Workspace npm
│   ├── typescript/               # Paket npm & API JavaScript (@typescript/typescript)
│   ├── typescript-wasip1-wasm/   # Build eksperimental wasip1/wasm
│   ├── vscode-typescript/        # Ekstensi VS Code (native-preview)
│   └── vscode-typescript-nightly/# Ekstensi VS Code Nightly
├── .devcontainer/                # Konfigurasi dev container
├── go.work                       # Go workspace: ./tools dan ./tsc
├── Herebyfile.mjs                # Definisi tugas `hereby`
└── package.json                  # Root npm workspace (@typescript/repo)
```

Direktori penting di dalam `tsc/internal` mencakup antara lain `scanner`, `parser`, `binder`, `checker`, `compiler`, `transformers`, `printer`, `ls`, `lsp`, `api`, `project`, `tsoptions`, `module`, dan `vfs`. Fungsi rincian setiap paket tidak dapat dipastikan dari kode sumber yang diberikan (hanya nama direktori yang terlihat).

Bagian Go dan JavaScript dihubungkan oleh `go.work` (`./tools`, `./tsc`) dan npm workspaces (`packages/*`). Menurut `AGENTS.md`, sebagian besar pengembangan compiler berlangsung di `tsc/internal`, dan sebagian besar perilakunya dapat diuji melalui tes compiler.

## Prasyarat

| Komponen | Versi / Keterangan | Sumber |
|---|---|---|
| Go | `1.27` | `tsc/go.mod`, `tools/go.mod`, `go.work` |
| Node.js (root repositori) | `>=22.18` (Volta menyematkan `24.22.2`) | `package.json` |
| npm | `11.21.1` (`packageManager`, Volta) | `package.json` |
| Node.js (paket `@typescript/typescript`) | `>=16.20.0` | `packages/typescript/package.json` |
| VS Code (ekstensi) | `^1.126.0` | `packages/vscode-typescript/package.json` |

Sistem operasi yang didukung secara resmi: tidak dapat dipastikan dari kode sumber. (Terdapat kode khusus Windows/Unix pada `go.mod` seperti `go-winio` dan alat `machotool` untuk binary macOS, tetapi daftar platform resmi tidak tercantum.)

## Instalasi

Karena semua paket npm di repositori ini bertanda `"private": true`, instalasi dilakukan dari sumber (clone repositori), bukan dari registry. Kunci publikasi ke npm tidak dapat dipastikan dari materi.

```sh
git clone https://github.com/microsoft/TypeScript.git
cd TypeScript
npm ci        # atau: npm install
```

> Perintah `npm ci` bergantung pada keberadaan `package-lock.json` (terlihat pada struktur folder). Konfigurasi `allowScripts` di `package.json` mengizinkan skrip *install* untuk `dprint`, `esbuild`, dan `@vscode/vsce-sign`.

Opsional, pasang Git hook repositori:

```sh
npm run setup-hooks
```

## Cara Penggunaan

### Build dan jalankan tes

Seperti dijelaskan di `AGENTS.md`, tugas utama dijalankan dengan `hereby`:

```sh
npx hereby --tasks   # daftar semua tugas yang tersedia
npx hereby build     # build binary tsc (tidak diperlukan untuk menjalankan tes)
npx hereby test      # jalankan tes
npx hereby format    # format kode
npx hereby lint      # jalankan linter
```

Menjalankan satu tes compiler tertentu:

```sh
go -C ./tsc test -run='TestLocal/<nama tes>' ./internal/testrunner
```

Jika Anda mengubah fitur API TypeScript (misalnya kode di `packages/typescript/src/api/async/api.ts`), jalankan juga tes API:

```sh
npx hereby validate --api
```

### Mode CLI `tsc`

Biner `tsc` mendukung tiga mode yang dapat dipastikan dari `tsc/cmd/tsc/main.go`:

```sh
tsc [argumen ...]        # antarmuka baris perintah compiler
tsc --lsp [argumen ...]  # menjalankan language server
tsc --api [argumen ...]  # menjalankan API server
```

Daftar lengkap opsi compiler (misalnya flag `--project`) tidak dapat dipastikan dari kode sumber yang diberikan.

### Paket npm `@typescript/typescript`

Paket ini mengekspos `tsc` sebagai `bin` (`./bin/tsc.js`) dan subpath berikut. Nama fungsi/kelas di dalam setiap modul API tidak dapat dipastikan dari materi, sehingga hanya jalur impor yang didokumentasikan:

| Subpath | Keterangan |
|---|---|
| `@typescript/typescript` | Entri utama (`./lib/version.cjs`) |
| `@typescript/typescript/sync`, `/sync/transport` | API sinkron dan transport-nya |
| `@typescript/typescript/async`, `/async/transport` | API asinkron dan transport-nya |
| `@typescript/typescript/fs`, `/path`, `/proto` | Utilitas FS, path bertipe, dan tipe protokol |
| `@typescript/typescript/wasm` | Menjalankan API pada build `wasip1/wasm` (eksperimental) |
| `@typescript/typescript/ast` | Enum dan utilitas AST (`SyntaxKind`, `NodeFlags`, `ScriptTarget`, dll.) |
| `@typescript/typescript/ast/is`, `/factory`, `/utils`, `/scanner`, `/visitor`, `/clone` | Submodul AST |
| `@typescript/typescript/vscode` | API untuk ekstensi VS Code |
| `@typescript/typescript/schemas/*.schema.json` | Skema `tsconfig`, `jsconfig`, `contentmapper` |

Contoh impor (hanya ekspor yang terlihat di `src/ast/index.ts`):

```ts
import { SyntaxKind, ScriptTarget } from "@typescript/typescript/ast";
```

Untuk build WebAssembly eksperimental (`@typescript/typescript-wasip1-wasm`), modul mengekspor lokasi berkas `tsc.wasm`:

```ts
import { wasmURL } from "@typescript/typescript-wasip1-wasm";
// wasmURL: URL yang menunjuk ke ../lib/tsc.wasm
```

> Modul `wasm` ditandai `@experimental` dan dapat berubah tanpa pemberitahuan.

### Ekstensi VS Code

Ekstensi "TypeScript 7" (`native-preview`) aktif untuk `javascript`, `javascriptreact`, `typescript`, dan `typescriptreact`. Build dan mode *watch* dari root repositori:

```sh
npm run extension:build
npm run extension:watch
```

Perintah yang dikontribusikan (kategori "TypeScript") antara lain:
`typescript.native-preview.enable`, `.disable`, `.restart`, `.output.focus`, `.reportIssue`, `.selectVersion`, `.goToSourceDefinition`, `.sortImports`, dan `.removeUnusedImports`, serta perintah pengembang `.dev.runGC`, `.dev.saveHeapProfile`, `.dev.saveAllocProfile`, `.dev.startCPUProfile`, `.dev.stopCPUProfile`, dan `.initializeAPIConnection.ui`.

Pengaturan konfigurasi utama (semua berstatus *experimental* kecuali dinyatakan lain):

| Pengaturan | Tipe | Nilai bawaan |
|---|---|---|
| `js/ts.customConfigFileName` | string | `""` |
| `js/ts.trace.server` | `off` / `messages` / `verbose` | `verbose` |
| `js/ts.server.pprofDir` | string | – |
| `js/ts.tsdk.additionalLocations` | array of string | `[]` |
| `js/ts.showDebugInfo` | boolean | `false` |
| `js/ts.contentMappers.enabled` | boolean | `true` |
| `js/ts.server.goMemLimit` | string (pola `^[0-9]+(([KMGT]i)?B)?$`) | – |
| `js/ts.preferences.autoImportEntrypointDirectorySearch` | boolean | `false` |
| `js/ts.server.showFailedResponses` | `always` / `never` / `auto` | `auto` |
| `js/ts.server.trackFlakyDiagnostics` | `panic` / `log` / `never` / `auto` | `auto` |

Pengaturan lama berawalan `typescript.native-preview.*` masih ada namun ditandai *deprecated*.

## Perintah Pengembangan

Skrip yang tersedia di `package.json` root:

| Skrip | Menjalankan |
|---|---|
| `npm run build` | `hereby build` |
| `npm run build:watch` | `hereby build:watch` |
| `npm run build:watch:debug` | `hereby build:watch --debug` |
| `npm test` | `hereby test` |
| `npm run lint` | `hereby lint` |
| `npm run format` | `hereby format` |
| `npm run check:format` | `hereby check:format` |
| `npm run generate` | `hereby generate` |
| `npm run tidy` | `hereby tidy` |
| `npm run extension:build` | `npm run -w packages/vscode-typescript build` |
| `npm run extension:watch` | `npm run -w packages/vscode-typescript watch` |
| `npm run setup-hooks` | `node tools/scripts/link-hooks.mjs` |

Skrip pada `packages/typescript`: `generate`, `generate:ast`, `generate:encoder`, `generate:sync`, `build` (`tsc -b`), `build:test`, `test` / `test:only`, dan `test:browser-smoke:only`.

## Metadata Paket

### Root workspace: `@typescript/repo`

- Versi: `0.0.0` (private), lisensi `Apache-2.0`
- Workspaces: `packages/*`
- `devDependencies` utama: `@dprint/json ^0.26.0`, `@dprint/typescript ^0.101.0`, `@eslint/js ^9.39.5`, `@jakebailey/dprint-plugin-gofumpt ^0.0.20`, `@typescript-eslint/type-utils ^8.73.0`, `@typescript-eslint/utils ^8.73.0`, `@typescript/native file:./packages/typescript`, `@types/node ^22.20.5`, `@unicode/unicode-15.1.0 ^2.1.0`, `adm-zip ^0.6.1`, `binaryen ^132.0.0`, `chokidar ^6.0.0`, `dprint ^0.64.3`, `dprint-plugin-yaml ^0.6.0`, `eslint ^9.39.5`, `eslint-plugin-regexp ^3.3.3`, `globals ^17.14.0`, `hereby ^1.15.2`, `tar ^7.5.23`, `tinyexec ^1.3.1`, `typescript ^6.0.3`, `typescript-eslint ^8.73.0`
- `overrides`: `@microsoft/applicationinsights-web-basic 3.3.11`, `@microsoft/1ds-core-js 4.3.11`, `@microsoft/1ds-post-js 4.3.11`

### Paket workspace

| Paket | Nama | Versi | Keterangan |
|---|---|---|---|
| `packages/typescript` | `@typescript/typescript` | 7.1.0 | Paket npm & API; `type: module`; lisensi Apache-2.0; penulis Microsoft Corp.; devDependencies: `@types/node ^22.20.5`, `playwright ^1.65.1`, `tinybench ^6.2.3`, `vscode-jsonrpc ^10.0.0` |
| `packages/typescript-wasip1-wasm` | `@typescript/typescript-wasip1-wasm` | 0.0.0 | Dukungan eksperimental `wasip1/wasm` |
| `packages/vscode-typescript` | `native-preview` ("TypeScript 7") | 1.0.2 | Ekstensi VS Code; publisher `TypeScriptTeam`; `main: ./dist/extension.bundle.js` |
| `packages/vscode-typescript-nightly` | `vscode-typescript-nightly` ("TypeScript 7 Nightly") | 0.0.0 | Varian Nightly ekstensi VS Code |

### Modul Go

| Modul | Path | Go |
|---|---|---|
| Compiler & language server | `github.com/microsoft/TypeScript/tsc` | 1.27 |
| Perangkat bantu | `github.com/microsoft/TypeScript/tools` | 1.27 |

Dependensi langsung `tsc`: `github.com/Microsoft/go-winio v0.6.4`, `github.com/google/go-cmp v0.7.0`, `github.com/klauspost/compress v1.20.5`, `github.com/mackerelio/go-osstat v0.2.8`, `github.com/peter-evans/patience v0.3.0`, `github.com/zeebo/xxh3 v1.1.0`, `golang.org/x/sync v0.25.0`, `golang.org/x/sys v0.50.0`, `golang.org/x/term v0.48.0`, `golang.org/x/text v0.44.0`, `gotest.tools/v3 v3.5.2`. Perangkat `go tool`: `github.com/matryer/moq` dan `golang.org/x/tools/cmd/stringer`.

Dependensi langsung `tools`: `github.com/anchore/quill v0.7.1`, `github.com/blacktop/go-macho v1.1.298`, `github.com/golangci/plugin-module-register v0.1.2`, `golang.org/x/mod v0.43.0`, `golang.org/x/tools v0.53.0`, `gotest.tools/v3 v3.5.2`. Perangkat `go tool`: `gotest.tools/gotestsum`.

## Perangkat Bantu (`tools`)

| Perangkat | Penggunaan | Fungsi (dari kode) |
|---|---|---|
| `tools/cmd/checkmodpaths` | `checkmodpaths <path>` | Memeriksa seluruh path berkas di bawah direktori dengan `module.CheckFilePath` (mengabaikan entri berawalan `.` atau `_`). |
| `tools/cmd/import-localization` | `import-localization -source <json> -handback <json> -out <json>` | Mengimpor hasil lokalisasi OneLoc (berkas handback beserta metadata `.lct`) menjadi berkas JSON locale; mempertahankan terjemahan lama sampai pengganti selesai datang. |
| `tools/cmd/machotool` | `machotool <sign\|verify> <entitlements> <binary>` | Menandatangani atau memverifikasi *entitlements* pada binary Mach-O (diturunkan dari `anchore/quill`). |
| `tools/gen-proto` | `gen-proto <input path>.go <output path>.ts` | Menghasilkan berkas TypeScript (`APIMethodInfo`, dll.) dari definisi metode API di Go; keluaran berlabel "Code generated by gen-proto; DO NOT EDIT". |
| `tools/gen-preferences` | Cara pemanggilan tidak dapat dipastikan | Membaca skema JSON (`userPreferences.schema.json`) dan menghasilkan kode Go terformat. |
| `tools/customlint` | Plugin `golangci-lint` (`plugin.go`) | Aturan lint kustom, mis. `bitclear`, `casebody`, `checkchildren`, `shadow`, `unsafesafety`. Detail tiap aturan tidak dapat dipastikan. |
| `tools/hooks` | `pre-commit`, `post-checkout` | Dipasang lewat `npm run setup-hooks`. |
| `tools/pipelines` | Berkas YAML Azure Pipelines | Build, publish, kepatuhan, pemeliharaan rilis, dan pembaruan lokalisasi untuk compiler dan ekstensi VS Code. |

## Panduan Kontribusi

Petunjuk yang tersedia dalam materi (`AGENTS.md`):

1. Baca bagian **"Contributing to TypeScript (for Agents)"** pada `CONTRIBUTING.md` sebelum memulai pekerjaan. (Isi `CONTRIBUTING.md` tidak tersedia pada materi.)
2. Setiap perbaikan bug atau fitur baru harus disertai setidaknya satu kasus uji minimal **sebelum** implementasi. Proyek ini terutama memakai tes *snapshot/baseline/golden*.
3. Tes compiler baru ditulis sebagai berkas `.ts`/`.tsx` di `tsc/testdata/tests/cases/compiler/`, dengan direktif seperti `// @target: esnext`, `// @strict: true`, dan `// @filename: fileA.ts` (wajib hanya bila ada banyak berkas atau JavaScript tunggal). Beberapa nilai opsi dapat dipisah koma (mis. `@option: settingA,settingB`).
4. Keluaran tes ditulis ke `tsc/testdata/baselines/local`; bandingkan dengan `tsc/testdata/baselines/reference`. Perbedaan keluaran bukan kegagalan sesungguhnya. Terima baseline baru dengan:
   ```sh
   npx hereby baseline-accept
   ```
5. Urutan kerja yang disarankan (commit setelah tiap langkah): tulis tes → jalankan dan terima baseline → implementasikan perbaikan/fitur → jalankan ulang tes dan terima baseline.
6. Untuk tes konkurensi Go, utamakan `testing/synctest` daripada `sleep`, *polling*, atau `time.After`.
7. Masalah fitur editor tidak dapat diuji dengan tes compiler; diperlukan tes integrasi dengan language server.
8. Sebelum mengirim perubahan, jalankan `npx hereby format` dan `npx hereby lint`. Untuk perubahan API TypeScript, gunakan `npx hereby validate --api`.

## Keamanan

Jangan melaporkan kerentanan lewat *issue* publik GitHub. Laporkan ke Microsoft Security Response Center (MSRC): <https://msrc.microsoft.com/create-report>. Sebelum melapor, baca [TypeScript Security Properties](https://github.com/microsoft/TypeScript/wiki/tsc-Security-Properties). *Crash*, *stack overflow*, performa nonlinear, dan *hang* umumnya tidak dianggap kerentanan kecuali berujung pada eksekusi kode sewenang-wenang, dan harus dilaporkan melalui alur *issue* biasa. Komunikasi dilakukan dalam bahasa Inggris. Detail lengkap ada di `SECURITY.md`.

## Dukungan dan Kontak

- **Issue dan permintaan fitur:** <https://github.com/microsoft/TypeScript/issues> (cari *issue* yang ada sebelum membuat yang baru).
- **Pertanyaan penggunaan:** label [`typescript` di Stack Overflow](https://stackoverflow.com/questions/tagged/typescript) atau kanal `#typescript` di [Discord](https://discord.com/invite/typescript).
- **Kebijakan dukungan:** produk Microsoft yang menyertakan TypeScript mengikuti [Modern Support Policy](https://learn.microsoft.com/lifecycle/policies/modern); dukungan komunitas terbatas pada sumber daya di atas (lihat `SUPPORT.md`).
- **Penulis (metadata paket):** Microsoft Corp.
- **Situs:** <https://www.typescriptlang.org/>

## Lisensi

Proyek ini berlisensi **Apache License 2.0** (`LICENSE.txt`, `tsc/LICENSE`, dan bidang `license` pada `package.json`). Pemberitahuan komponen pihak ketiga ada di `NOTICE.txt`.

## Batasan Materi Sumber

README ini disusun hanya dari materi yang diberikan. Perlu diketahui:

- Total kode sumber melebihi batas 150.000 karakter sehingga sebagian berkas dilewati; isi `tsc/internal/*` (implementasi compiler) tidak tersedia.
- Bagian `scripts` pada `packages/vscode-typescript/package.json` terpotong pada materi (hanya 400 dari 425 baris ditampilkan).
- `CONTRIBUTING.md`, `Herebyfile.mjs`, dan `package-lock.json` disebutkan dalam struktur folder tetapi isinya tidak disertakan.
- Opsi lengkap CLI `tsc`, daftar platform resmi, dan lokasi keluaran build **tidak dapat dipastikan dari kode sumber**.