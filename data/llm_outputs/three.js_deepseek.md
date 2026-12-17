# three.js

Three.js adalah pustaka JavaScript lintas browser untuk membuat grafik 3D menggunakan WebGL dan WebGPU.

## Deskripsi

Three.js adalah pustaka JavaScript 3D yang menyediakan API untuk membuat dan menampilkan grafik 3D di browser. Berdasarkan metadata paket, deskripsinya adalah "JavaScript 3D library". Dokumentasi untuk LLM tersedia di `https://threejs.org/docs/llms.txt`, dan dokumentasi inline lengkap termasuk TSL tersedia di `https://threejs.org/docs/llms-full.txt`.

## Instalasi

Paket ini tersedia di ekosistem NPM dengan nama `three` (versi `0.187.0`). Perintah instalasi tidak dicantumkan secara eksplisit dalam kode sumber, namun sebagai paket NPM dapat dipasang melalui registry NPM. Titik masuk paket yang didefinisikan pada `package.json`:

- `main`: `./build/three.cjs`
- `module`: `./build/three.module.js`
- Ekspor `"."` dengan kondisi `import` → `./build/three.module.js` dan `require` → `./build/three.cjs`

Selain itu tersedia subpath ekspor:

- `./examples/fonts/*`
- `./examples/jsm/*`
- `./addons` → `./examples/jsm/Addons.js`
- `./addons/*` → `./examples/jsm/*`
- `./src/*`
- `./webgpu` → `./build/three.webgpu.js`
- `./tsl` → `./build/three.tsl.js`

### Prasyarat

Berdasarkan `package.json`:

- Tipe modul: `"type": "module"`
- Target browser (browserslist): `> 1%, not dead, not ie 11, not op_mini all`

Versi runtime Node.js secara eksplisit tidak dapat dipastikan dari kode sumber yang diberikan (tidak ada field `engines` pada `package.json`).

## Cara Penggunaan

Contoh kode penggunaan tidak disediakan secara eksplisit dalam kode sumber. Namun, dari struktur ekspor publik dapat dipastikan bahwa pustaka mengekspor `WebGLRenderer`, `WebGLCubeRenderTarget`, `ShaderLib`, `UniformsLib`, `UniformsUtils`, `ShaderChunk`, `PMREMGenerator`, dan `WebGLUtils` dari `src/Three.js`, serta seluruh ekspor inti dari `src/Three.Core.js` dan `src/Three.Nodes.js` (melalui `src/Three.TSL.js`).

### Perintah CLI (dari `package.json`)

| Perintah | Aksi |
| --- | --- |
| `npm run start` | Menjalankan `npm run dev` |
| `npm run dev` | `node utils/build/dev.js && node utils/server.js -p 8080` |
| `npm run preview` | `node utils/build/preview.js` |
| `npm run build` | `rollup -c utils/build/rollup.config.js` |
| `npm run build-docs` | `jsdoc -c utils/docs/jsdoc.config.json && npm run build-llms` |
| `npm run build-llms` | `node utils/llms/build.js` |
| `npm run lint` | `npm run lint-core` |
| `npm run lint-fix` | Menjalankan lint `--fix` untuk core, addons, examples, editor, manual, test, utils, dan tsl |
| `npm run test` | `npm run lint && npm run test-unit && npm run test-unit-addons` |
| `npm run test-unit` | `node test/unit/puppeteer.unit.js --testPage=UnitTests.html --mode=headless` |
| `npm run test-unit-headful` | Varian headful dari unit test |
| `npm run test-unit-addons` | Unit test untuk addons (headless) |
| `npm run test-unit-addons-headful` | Unit test addons (headful) |
| `npm run test-e2e` | `node test/e2e/puppeteer.js` |
| `npm run test-e2e-cov` | `node test/e2e/check-coverage.js` |
| `npm run test-e2e-webgpu` | `node test/e2e/puppeteer.js --webgpu` |
| `npm run test-treeshake` | `rollup -c test/rollup.treeshake.config.js` |
| `npm run make-screenshot` | `node test/e2e/puppeteer.js --make` |
| `npm run make-tsl-reference` | `node test/unit/tsl/make.js` |
| `npm run benchmark-node-material-instance` | `node test/benchmarks/node-material-instance.js` |

Server pengembangan (`utils/server.js`) dapat dijalankan dalam mode CLI dan menerima argumen `-p <port>` (default `8080`). Jika port sedang digunakan, server mencoba port berikutnya hingga 20 percobaan. Server menampilkan alamat `http://localhost:<port>/` serta alamat jaringan IPv4 non-internal.

## Fitur Utama

Berdasarkan kata kunci pada `package.json` dan struktur sumber:

- Rendering 3D melalui WebGL dan WebGL2 (`src/renderers/`)
- Dukungan WebGPU (`./webgpu`, `src/Three.WebGPU.js`)
- Dukungan WebXR (folder `src/renderers/webxr`)
- Web Audio (`src/audio/`)
- Canvas dan SVG (kata kunci paket)
- HTML5 dan virtual/augmented reality (kata kunci paket)
- Sistem node/TSL (Three.js Shading Language) melalui `./tsl`, `src/nodes/`, `src/Three.TSL.js`, `src/Three.Nodes.js`, dan `src/nodes/TSL.js`
- Inti pustaka mencakup: animasi, kamera, geometri, material, tekstur, lampu, pemuat (loaders), pembantu (helpers), matematika, objek, scene, dan renderer (tercermin pada struktur `src/`)

## Prasyarat

- Ekosistem: NPM
- Tipe paket: modul ES (`"type": "module"`)
- Target browser: `> 1%, not dead, not ie 11, not op_mini all`
- Versi Node.js minimum: tidak dapat dipastikan dari kode sumber

## Panduan Kontribusi

Berdasarkan `AGENTS.md`:

- Targetkan branch `dev` untuk branch dasar dan pull request.
- Selesaikan masalah nyata yang dapat direproduksi; jangan mengirim perbaikan spekulatif.
- Jaga diff tetap minimal; hindari refactor gaya yang tidak terkait.
- Jangan pernah meng-commit `build/` atau `docs/` — keduanya dihasilkan otomatis dan ditolak CI pada pull request.
- Gaya kode MDCS: indentasi tab, tanda kutip tunggal, spasi di dalam tanda kurung/kurung kurawal (lihat `eslint.config.js`).
- JSDoc: gunakan `@return` (bukan `@returns`), `@augments` (bukan `@extends`), sertakan tipe pada tag `@param` dan `@return`.
- Hindari alokasi per-frame pada jalur panas (render, math, loop pembaruan); gunakan objek scratch tingkat modul (mis. `_v1`, `_m1`).
- Deklarasikan field di awal konstruktor dengan tipe konsisten; hindari menambah/menghapus properti secara dinamis.
- Jaga penambahan `src/` tetap ramping dan bebas efek samping tingkat atas yang tidak diinginkan.

Verifikasi yang disarankan:

- `npx eslint <path>` untuk file yang diubah
- `npm run test-unit` — unit test inti
- `npm run test-unit-addons` — unit test addons
- `npm run test` — menjalankan `lint`, `test-unit`, dan `test-unit-addons`
- `npm run build && npm run test-treeshake` — verifikasi build dan tree-shaking saat memodifikasi `src/` (kembalikan `build/` setelahnya)
- `npm run test-e2e-cov` — verifikasi cakupan contoh saat menambah/menghapus contoh

Tata letak repositori menurut `AGENTS.md`:

- `src/` — pustaka inti (`src/renderers/` untuk WebGL & WebGPU, `src/nodes/` untuk TSL/sistem node)
- `examples/jsm/` — addons (kontrol, loader, post-processing, dll.)
- `examples/` — contoh HTML (terindeks di `examples/files.json`)
- `test/unit/` — unit test QUnit (harus mengimpor dari `src/`, tidak pernah dari `build/`)
- `build/`, `docs/` — artefak yang dihasilkan; jangan diedit atau di-commit

## Lisensi

MIT License — Copyright © 2010-2026 three.js authors. Lihat file `LICENSE` untuk teks lengkap.

## Kontak / Penulis

- Penulis: `mrdoob`
- Laporan bug: `https://github.com/mrdoob/three.js/issues`
- Homepage: `https://threejs.org/`
- Repositori: `https://github.com/mrdoob/three.js` (git)

### Kebijakan Keamanan

Berdasarkan `SECURITY.md`: laporkan kerentanan secara privat, jangan sebagai isu publik. Kirim email ke `hello@mrdoob.com` dengan deskripsi kerentanan, dampaknya, dan cara mereproduksi. Proyek ini dikelola oleh sukarelawan dan meminta waktu 90 hari untuk memperbaiki sebelum eksposur publik.

## Metadata Paket

| Field | Nilai |
| --- | --- |
| Nama | `three` |
| Versi | `0.187.0` |
| Deskripsi | JavaScript 3D library |
| Tipe | `module` |
| Lisensi | MIT |
| Penulis | `mrdoob` |
| Main | `./build/three.cjs` |
| Module | `./build/three.module.js` |
| Homepage | `https://threejs.org/` |
| Repositori | `https://github.com/mrdoob/three.js` |
| Direktori | doc: `docs`, example: `examples`, test: `test` |
| `sideEffects` | `./src/nodes/**/*` |

Kata kunci: `three`, `three.js`, `javascript`, `3d`, `virtual-reality`, `augmented-reality`, `webgl`, `webgl2`, `webaudio`, `webgpu`, `webxr`, `canvas`, `svg`, `html5`.

### Dependensi Pengembangan

`@eslint/js` `^9.0.0`, `@rollup/plugin-node-resolve` `^16.0.0`, `@rollup/plugin-terser` `^1.0.0`, `eslint` `^10.8.0`, `eslint-config-mdcs` `^5.0.0`, `eslint-plugin-compat` `^7.0.0`, `eslint-plugin-html` `^8.1.3`, `eslint-plugin-jsdoc` `^65.0.0`, `globals` `^17.0.0`, `jpeg-js` `^0.4.4`, `jsdoc` `^4.0.5`, `magic-string` `^1.0.0`, `pngjs` `^7.0.0`, `puppeteer` `^25.0.0`, `rollup` `^4.6.0`, `turndown` `^7.2.2`.

Dependensi runtime (non-dev): tidak ada yang tercantum di `package.json`.

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada URL badge yang tercantum).

## Arsitektur

Struktur folder tingkat atas:

- `src/` — pustaka inti:
  - `animation/` (termasuk `tracks/`)
  - `audio/`
  - `cameras/`
  - `core/`
  - `extras/` (termasuk `core/`, `curves/`, `lib/`)
  - `geometries/`
  - `helpers/`
  - `lights/` (termasuk `webgpu/`)
  - `loaders/` (termasuk `nodes/`)
  - `materials/` (termasuk `nodes/`)
  - `math/` (termasuk `interpolants/`)
  - `nodes/` (termasuk `accessors/`, `code/`, `core/`, `display/`, `fog/`, `functions/`, `geometry/`, `gpgpu/`, `lighting/`, `materialx/`, `math/`, `parsers/`, `pmrem/`, `procedural/`, `shapes/`, `tsl/`, `utils/`)
  - `objects/`
  - `renderers/` (termasuk `common/`, `shaders/`, `webgl/`, `webgl-fallback/`, `webgpu/`, `webxr/`)
  - `scenes/`
  - `textures/`
  - Berkas titik masuk: `Three.js`, `Three.Core.js`, `Three.Legacy.js`, `Three.Nodes.js`, `Three.TSL.js`, `Three.WebGPU.js`, `constants.js`, `utils.js`
- `devtools/` — ekstensi devtools (manifest, panel, bridge, content-script, highlight, preview, ikon)
- `editor/` — editor berbasis web (CSS, JS, images, `index.html`, `manifest.json`, `sw.js`) dengan modul seperti `Editor.js`, `Viewport.js`, `Sidebar.*`, `Menubar.*`, `Loader.js`, `History.js`, `Storage.js`, `Command.js`, `Player.js`, `Script.js`
- `examples/` — contoh HTML (terindeks di `examples/files.json` menurut `AGENTS.md`)
- `manual/` — manual HTML dengan `list.json`, halaman di `pages/`, dan sumber daya pendukung
- `tsl/` — panduan TSL (halaman `index.html`, `Guide.md`, JS editor/panduan)
- `utils/` — utilitas build dan server (`server.js`, `changelog.js`, `generateDFGLUT.js`, `generateMaterialXNodeInterfaceRegistry.js`, `generatePMREM.js`, `packLDrawModel.mjs`, `llms/build.js`)
- `files/` — `main.css`
- Berkas tingkat atas: `AGENTS.md`, `eslint.config.js`, `LICENSE`, `llms.txt`, `package.json`, `package-lock.json`, `SECURITY.md`

Berkas `package.json` mendefinisikan `files` yang dipublikasikan: `build`, `examples/jsm`, `LICENSE`, `package.json`, `README.md`, `src`.