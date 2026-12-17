# three.js

![Versi](https://img.shields.io/badge/versi-0.187.0-blue)
![Lisensi](https://img.shields.io/badge/lisensi-MIT-green)
![Ekosistem](https://img.shields.io/badge/ekosistem-NPM-red)
![Modul](https://img.shields.io/badge/modul-ES%20Modules%20%2B%20CJS-yellow)

Pustaka JavaScript lintas-browser untuk membuat grafis 3D menggunakan **WebGL** dan **WebGPU**.

- Nama paket NPM: `three`
- Beranda: <https://threejs.org/>
- Repositori: <https://github.com/mrdoob/three.js>
- Pelacak isu: <https://github.com/mrdoob/three.js/issues>
- Dokumentasi untuk LLM: <https://threejs.org/docs/llms.txt> (lengkap beserta TSL: <https://threejs.org/docs/llms-full.txt>)

## Daftar Isi

1. [Deskripsi Proyek](#deskripsi-proyek)
2. [Fitur Utama](#fitur-utama)
3. [Prasyarat](#prasyarat)
4. [Instalasi](#instalasi)
5. [Cara Penggunaan](#cara-penggunaan)
6. [Skrip NPM](#skrip-npm)
7. [Arsitektur dan Struktur Folder](#arsitektur-dan-struktur-folder)
8. [Metadata Paket](#metadata-paket)
9. [Panduan Kontribusi](#panduan-kontribusi)
10. [Keamanan](#keamanan)
11. [Lisensi](#lisensi)
12. [Kontak dan Penulis](#kontak-dan-penulis)
13. [Batasan Dokumen Ini](#batasan-dokumen-ini)

## Deskripsi Proyek

three.js adalah pustaka JavaScript 3D (`"description": "JavaScript 3D library"` pada `package.json`). Menurut `llms.txt`, pustaka ini adalah pustaka JavaScript lintas-browser untuk membuat grafis 3D dengan WebGL dan WebGPU.

Kata kunci paket: `three`, `three.js`, `javascript`, `3d`, `virtual-reality`, `augmented-reality`, `webgl`, `webgl2`, `webaudio`, `webgpu`, `webxr`, `canvas`, `svg`, `html5`.

Repositori ini juga memuat beberapa aplikasi pendukung: **editor** visual, **manual** (panduan belajar), **TSL Guide** (panduan Three Shading Language), serta ekstensi **devtools** untuk browser.

## Fitur Utama

Daftar berikut disusun dari struktur folder `src/` dan daftar ekspor pada `src/Three.Core.js` serta `src/Three.js`.

- **Renderer**: `WebGLRenderer`, `WebGLRenderTarget`, `WebGLCubeRenderTarget`, `WebGLArrayRenderTarget`, `WebGL3DRenderTarget`, dukungan WebXR (`WebXRController`), serta folder renderer `webgpu` dan `webgl-fallback`.
- **Scene dan objek**: `Scene`, `Fog`, `FogExp2`, `Mesh`, `InstancedMesh`, `BatchedMesh`, `SkinnedMesh`, `Skeleton`, `Bone`, `Line`, `LineLoop`, `LineSegments`, `Points`, `Sprite`, `LOD`, `Group`.
- **Geometri**: `BoxGeometry`, `SphereGeometry`, `CylinderGeometry`, `ConeGeometry`, `TorusGeometry`, `TorusKnotGeometry`, `CapsuleGeometry`, `ExtrudeGeometry`, `LatheGeometry`, `TubeGeometry`, `ShapeGeometry`, `PolyhedronGeometry` (beserta turunannya), `EdgesGeometry`, `WireframeGeometry`, dan lainnya.
- **Material**: `MeshBasicMaterial`, `MeshLambertMaterial`, `MeshPhongMaterial`, `MeshStandardMaterial`, `MeshPhysicalMaterial`, `MeshToonMaterial`, `MeshMatcapMaterial`, `MeshNormalMaterial`, `MeshDepthMaterial`, `MeshDistanceMaterial`, `ShaderMaterial`, `RawShaderMaterial`, `LineBasicMaterial`, `LineDashedMaterial`, `PointsMaterial`, `SpriteMaterial`, `ShadowMaterial`, serta folder `materials/nodes`.
- **Cahaya**: `AmbientLight`, `DirectionalLight`, `HemisphereLight`, `PointLight`, `SpotLight`, `RectAreaLight`, `LightProbe`, beserta kelas bayangan (`LightShadow`, `DirectionalLightShadow`, `PointLightShadow`, `SpotLightShadow`).
- **Kamera**: `PerspectiveCamera`, `OrthographicCamera`, `ArrayCamera`, `CubeCamera`, `StereoCamera`.
- **Tekstur**: `Texture`, `CanvasTexture`, `VideoTexture`, `VideoFrameTexture`, `DataTexture`, `DataArrayTexture`, `Data3DTexture`, `DepthTexture`, `CubeTexture`, `CubeDepthTexture`, `CompressedTexture` (dan varian array/cube), `FramebufferTexture`, `ExternalTexture`, `HTMLTexture`.
- **Animasi**: `AnimationClip`, `AnimationMixer`, `AnimationAction`, `AnimationObjectGroup`, `KeyframeTrack`, `PropertyBinding`, `PropertyMixer`, serta folder `animation/tracks`.
- **Audio** (Web Audio): `Audio`, `AudioListener`, `AudioAnalyser`, `AudioContext`, `PositionalAudio`.
- **Loader**: `FileLoader`, `ImageLoader`, `ImageBitmapLoader`, `TextureLoader`, `CubeTextureLoader`, `DataTextureLoader`, `CompressedTextureLoader`, `AudioLoader`, `AnimationLoader`, `BufferGeometryLoader`, `MaterialLoader`, `ObjectLoader`, `LoadingManager`, `Cache`.
- **Matematika**: `Vector2/3/4`, `Matrix2/3/4`, `Quaternion`, `Euler`, `Color`, `ColorManagement`, `Box2`, `Box3`, `Sphere`, `Plane`, `Ray`, `Frustum`, `FrustumArray`, `Line3`, `Triangle`, `Spherical`, `Cylindrical`, `SphericalHarmonics3`, `MathUtils`, dan folder `interpolants`.
- **Inti dan utilitas**: `BufferGeometry`, `BufferAttribute` (dan varian instanced/interleaved), `Object3D`, `Raycaster`, `Layers`, `Clock`, `Timer`, `EventDispatcher`, `Uniform`, `UniformsGroup`, `RenderTarget`, `RenderTarget3D`.
- **Helper**: `ArrowHelper`, `AxesHelper`, `Box3Helper`, `BoxHelper`, `CameraHelper`, `DirectionalLightHelper`, `GridHelper`, `HemisphereLightHelper`, `PlaneHelper`, `PointLightHelper`, `PolarGridHelper`, `SkeletonHelper`, `SpotLightHelper`.
- **Extras**: `Earcut`, `ShapeUtils`, `ImageUtils`, `DataUtils`, `TextureUtils`, `PMREMGenerator`, `Controls`, serta folder `core`, `curves`, dan `lib`.
- **Sistem node dan TSL (Three Shading Language)**: folder `src/nodes` dengan entri `Nodes.js` dan `TSL.js`, tersedia lewat entri paket `three/tsl` dan `three/webgpu`.
- **Addons**: kumpulan kontrol, loader, post-processing, dan lainnya di `examples/jsm`, diekspos lewat `three/addons` (menurut `AGENTS.md`).

## Prasyarat

- **Browser**: `browserslist` pada `package.json` adalah `> 1%, not dead, not ie 11, not op_mini all`.
- **Node.js dan NPM** (hanya untuk pengembangan atau menjalankan skrip repositori): *Tidak dapat dipastikan dari kode sumber* versi minimum Node.js yang dibutuhkan. Karena `utils/server.js` memakai ES Modules dan `await` tingkat atas, gunakan Node.js versi terbaru yang mendukung fitur tersebut.
- **Sistem operasi**: Tidak dapat dipastikan dari kode sumber.

## Instalasi

### Sebagai paket NPM

Paket ini terdaftar di NPM dengan nama `three`:

```bash
npm install three
```

> Catatan: perintah di atas mengikuti konvensi NPM standar dari nama paket. Perintah instalasi untuk pengguna tidak tertulis eksplisit dalam materi sumber (halaman `manual/pages/installation.html` ada di struktur folder, tetapi isinya tidak disertakan).

### Untuk pengembangan dari repositori

```bash
git clone https://github.com/mrdoob/three.js
cd three.js
npm install
```

URL repositori diambil dari `package.json`. Repositori menyertakan `package-lock.json` (`lockfileVersion` 3).

## Cara Penggunaan

### Titik masuk paket

Berdasarkan field `exports` pada `package.json`:

| Impor | Berkas |
| --- | --- |
| `three` (`import`) | `./build/three.module.js` |
| `three` (`require`) | `./build/three.cjs` |
| `three/webgpu` | `./build/three.webgpu.js` |
| `three/tsl` | `./build/three.tsl.js` |
| `three/addons` | `./examples/jsm/Addons.js` |
| `three/addons/*` | `./examples/jsm/*` |
| `three/examples/fonts/*` | `./examples/fonts/*` |
| `three/examples/jsm/*` | `./examples/jsm/*` |
| `three/src/*` | `./src/*` |

Direktori `build/` dibuat otomatis (lihat `AGENTS.md`), jadi tidak ada di repositori sumber.

### Contoh impor

Contoh berikut mengikuti pola impor yang dipakai di `tsl/js/Guide.js`:

```js
import * as THREE from 'three';
import * as TSL from 'three/tsl';

import { Inspector } from 'three/addons/inspector/Inspector.js';
```

### Import map di browser

Pola import map berikut diambil dari `editor/index.html` (path relatif terhadap folder `editor/` di repositori):

```html
<script type="importmap">
	{
		"imports": {
			"three": "../build/three.module.js",
			"three/webgpu": "../build/three.webgpu.js",
			"three/addons/": "../examples/jsm/"
		}
	}
</script>
```

Untuk WebGPU/TSL, `tsl/index.html` memetakan `three` dan `three/webgpu` ke `../build/three.webgpu.js` serta `three/tsl` ke `../build/three.tsl.js`.

### Menjalankan server pengembangan lokal

```bash
npm run dev
```

Skrip ini menjalankan `node utils/build/dev.js` lalu `node utils/server.js -p 8080`. Server statis di `utils/server.js` memiliki perilaku berikut:

- Port bawaan `8080`, dapat diubah dengan opsi `-p`, misalnya `node utils/server.js -p 3000`.
- Jika port terpakai, server mencoba port berikutnya (maksimal 20 percobaan) dan menampilkan pemberitahuan.
- Menampilkan alamat `localhost` dan alamat jaringan IPv4 saat berjalan.
- Menampilkan daftar direktori jika tidak ada `index.html`, dan mencoba menambahkan `.html` ke path yang tidak ditemukan.
- Mendukung permintaan `Range` (respons 206) dan memblokir path traversal (respons 403).
- Mengenali tipe MIME antara lain `.glb`, `.gltf`, `.hdr`, `.exr`, `.fbx`, `.wasm`, dan `.ktx2`.
- Ditutup dengan `Ctrl+C`.

Server juga diekspor sebagai fungsi `createServer( options )` (opsi `root` untuk direktori akar).

### Aplikasi yang ada di repositori

Dengan server berjalan, halaman-halaman berikut dapat dibuka dari akar repositori:

| Aplikasi | Berkas | Keterangan |
| --- | --- | --- |
| Editor | `editor/index.html` | three.js editor (lihat bagian Arsitektur). |
| Manual | `manual/index.html` | Panduan belajar, daftar halaman di `manual/list.json`. |
| TSL Guide | `tsl/index.html` | Panduan TSL dengan playground kode dan pratinjau 3D. |

## Skrip NPM

Seluruhnya dari field `scripts` pada `package.json`.

| Perintah | Menjalankan |
| --- | --- |
| `npm start` | `npm run dev` |
| `npm run dev` | `node utils/build/dev.js && node utils/server.js -p 8080` |
| `npm run build` | `rollup -c utils/build/rollup.config.js` |
| `npm run build-docs` | `jsdoc -c utils/docs/jsdoc.config.json && npm run build-llms` |
| `npm run build-llms` | `node utils/llms/build.js` |
| `npm run preview` | `node utils/build/preview.js` |
| `npm test` | `npm run lint && npm run test-unit && npm run test-unit-addons` |
| `npm run lint` | `npm run lint-core` (`eslint src`) |
| `npm run lint-core` | `eslint src` |
| `npm run lint-addons` | `eslint examples/jsm` |
| `npm run lint-examples` | `eslint examples` |
| `npm run lint-editor` | `eslint editor` |
| `npm run lint-manual` | `eslint manual` |
| `npm run lint-test` | `eslint test` |
| `npm run lint-utils` | `eslint utils` |
| `npm run lint-tsl` | `eslint tsl` |
| `npm run lint-fix` | Menjalankan seluruh lint di atas dengan `--fix` |
| `npm run test-unit` | Uji unit (Puppeteer, headless) dengan `UnitTests.html` |
| `npm run test-unit-headful` | Sama, mode headful |
| `npm run test-unit-addons` | Uji unit addon (Puppeteer, headless) dengan `UnitTestsAddons.html` |
| `npm run test-unit-addons-headful` | Sama, mode headful |
| `npm run test-e2e` | `node test/e2e/puppeteer.js` |
| `npm run test-e2e-cov` | `node test/e2e/check-coverage.js` |
| `npm run test-e2e-webgpu` | `node test/e2e/puppeteer.js --webgpu` |
| `npm run test-treeshake` | `rollup -c test/rollup.treeshake.config.js` |
| `npm run make-screenshot` | `node test/e2e/puppeteer.js --make` |
| `npm run make-tsl-reference` | `node test/unit/tsl/make.js` |
| `npm run benchmark-node-material-instance` | `node test/benchmarks/node-material-instance.js` |

## Arsitektur dan Struktur Folder

Deskripsi di bawah disimpulkan dari nama folder dan berkas pada struktur yang diberikan.

```text
three.js
├── devtools/   Ekstensi browser devtools (manifest.json, panel/, content-script.js, background.js, dll.)
├── editor/     three.js editor (index.html, js/, css/, manifest.json, sw.js)
├── files/      Aset bersama (main.css)
├── manual/     Manual/panduan (index.html, list.json, pages/, resources/, 3rdparty/)
├── src/        Pustaka inti
├── tsl/        TSL Guide (index.html, content/Guide.md, js/, css/)
├── utils/      Skrip utilitas dan server pengembangan
├── AGENTS.md
├── eslint.config.js
├── LICENSE
├── llms.txt
├── package.json
├── package-lock.json
└── SECURITY.md
```

### `src/`

| Folder / berkas | Isi |
| --- | --- |
| `animation/` | Sistem animasi (clip, mixer, action, track). |
| `audio/` | Audio dan audio posisional. |
| `cameras/` | Kelas kamera. |
| `core/` | `Object3D`, `BufferGeometry`, atribut buffer, `Raycaster`, `Clock`, `Timer`, `EventDispatcher`, `Layers`, `RenderTarget`, dll. |
| `extras/` | `core`, `curves`, `lib`, `PMREMGenerator`, `Earcut`, `ShapeUtils`, dll. |
| `geometries/` | Geometri primitif dan turunannya. |
| `helpers/` | Helper visual untuk debugging. |
| `lights/` | Cahaya dan bayangan (termasuk subfolder `webgpu`). |
| `loaders/` | Loader berkas dan tekstur (termasuk subfolder `nodes`). |
| `materials/` | Material (termasuk subfolder `nodes`). |
| `math/` | Vektor, matriks, kuaternion, warna, bentuk geometri matematis, interpolan. |
| `nodes/` | Sistem node dan TSL: `accessors`, `code`, `core`, `display`, `fog`, `functions`, `geometry`, `gpgpu`, `lighting`, `materialx`, `math`, `parsers`, `pmrem`, `procedural`, `shapes`, `tsl`, `utils`, serta `Nodes.js` dan `TSL.js`. |
| `objects/` | Objek yang dapat dirender (Mesh, Line, Points, Sprite, LOD, dll.). |
| `renderers/` | `common`, `shaders`, `webgl`, `webgl-fallback`, `webgpu`, `webxr`, serta `WebGLRenderer` dan render target. |
| `scenes/` | `Scene`, `Fog`, `FogExp2`. |
| `textures/` | Kelas tekstur. |
| `constants.js` | Konstanta (termasuk `REVISION`, `MOUSE`, `TOUCH`, mode culling dan bayangan). |
| `utils.js` | Utilitas internal dan fungsi log (`log`, `warn`, `error`, `warnOnce`, `createCanvasElement`). |

Berkas entri di `src/`:

| Berkas | Keterangan |
| --- | --- |
| `Three.Core.js` | Ekspor kelas-kelas inti tanpa renderer WebGL. |
| `Three.js` | Mengekspor `Three.Core.js` ditambah `WebGLRenderer`, `WebGLCubeRenderTarget`, `ShaderLib`, `UniformsLib`, `UniformsUtils`, `ShaderChunk`, `PMREMGenerator`, `WebGLUtils`. |
| `Three.WebGPU.js` | Entri WebGPU (isi tidak disertakan dalam materi). |
| `Three.Nodes.js` | Entri sistem node. |
| `Three.TSL.js` | Mengekspor ulang `Three.Nodes.js`. |
| `Three.Legacy.js` | Dire-ekspor oleh `Three.Core.js`. |

Perilaku yang terlihat di `Three.Core.js`:

- Mengirim event `register` berisi `revision` ke `__THREE_DEVTOOLS__` bila objek tersebut ada, yang menghubungkannya dengan ekstensi `devtools`.
- Menetapkan `window.__THREE__` ke nilai `REVISION`, dan mengeluarkan peringatan bila three.js terimpor lebih dari satu instans.

### Editor (`editor/`)

- Aplikasi web bernama "three.js editor" dengan `manifest.json` (PWA) dan `sw.js`. Service worker ini melepas registrasinya sendiri dan menghapus seluruh cache saat diaktifkan.
- Modul utama di `editor/js/`: `Editor`, `Viewport` (termasuk `Viewport.Pathtracer`, `Viewport.XR`, `Viewport.ViewHelper`), `Sidebar.*` (geometri, material, objek, scene, skrip, proyek, pengaturan), `Menubar.*`, `Toolbar`, `Script`, `Player`, `Animation`, `History`, `Storage`, `Loader`, `Selector`, `Config`, serta folder `commands`.
- `editor/index.html` mengekspos `window.editor` dan `window.THREE`.
- Memuat CodeMirror, Esprima, JSONLint, Acorn, Tern, dan signals dari `editor/js/libs`, serta sumber dari CDN: `three-gpu-pathtracer@0.0.23`, `three-mesh-bvh@0.7.4`, dan `draco_encoder` dari `google/draco@1.5.7`.

### Manual (`manual/`)

`manual/index.html` memuat halaman dari `manual/pages/` ke dalam iframe berdasarkan `manual/list.json`. Kategori pada `list.json`: Getting Started, Next Steps, Basics, Fundamentals, Tips, Optimization, Solutions, WebGPU, WebXR, dan Reference. Topik antara lain pembuatan scene, kamera, cahaya, bayangan, material, tekstur, animasi, manajemen warna, pemuatan model (glTF dan OBJ), post-processing, WebGPURenderer, dan dasar-dasar WebXR.

### TSL Guide (`tsl/`)

- `tsl/index.html` adalah "TSL Guide" dengan sidebar daftar isi, pencarian, tombol playground, penyalinan Markdown, dan pratinjau 3D.
- Isi panduan berada di `tsl/content/Guide.md`, dirender oleh `tsl/js/Guide.js` bersama manajer pencarian, riwayat, tata letak, konsol, dan playground.
- Memakai pustaka dari CDN pada import map: `marked`, `acorn`, `eslint-linter-browserify`, `mermaid`, dan `tsl-textures`.

### Devtools (`devtools/`)

Berisi `manifest.json`, `background.js`, `bridge.js`, `content-script.js`, `devtools.js`, `highlight.js`, `preview.js`, `constants.js`, `index.html`, dan folder `panel/` serta `icons/`. Isi berkas-berkas ini tidak disertakan dalam materi, sehingga fungsi detailnya tidak dapat dipastikan.

### Utilitas (`utils/`)

`server.js` (server pengembangan), `changelog.js`, `generateDFGLUT.js`, `generateMaterialXNodeInterfaceRegistry.js`, `generatePMREM.js`, `packLDrawModel.mjs`, dan `llms/build.js` (dipanggil oleh `npm run build-llms`).

## Metadata Paket

| Field | Nilai |
| --- | --- |
| Nama | `three` |
| Versi | `0.187.0` |
| Deskripsi | JavaScript 3D library |
| Tipe modul | `module` |
| `main` | `./build/three.cjs` |
| `module` | `./build/three.module.js` |
| Lisensi | MIT |
| Penulis | mrdoob |
| `sideEffects` | `./src/nodes/**/*` |
| Berkas yang dipublikasikan (`files`) | `build`, `examples/jsm`, `LICENSE`, `package.json`, `README.md`, `src` |
| `directories` | `doc`: `docs`, `example`: `examples`, `test`: `test` |
| `allowScripts` | `puppeteer`: `true`, `fsevents`: `true` |

> Konstanta `REVISION` di `src/constants.js` bernilai `188dev`, sedangkan `package.json` menyatakan versi `0.187.0`. Keduanya tercatat apa adanya dari materi.

### Dependensi

`package.json` tidak mencantumkan `dependencies` (runtime). Seluruhnya adalah `devDependencies`:

| Paket | Versi |
| --- | --- |
| `@eslint/js` | `^9.0.0` |
| `@rollup/plugin-node-resolve` | `^16.0.0` |
| `@rollup/plugin-terser` | `^1.0.0` |
| `eslint` | `^10.8.0` |
| `eslint-config-mdcs` | `^5.0.0` |
| `eslint-plugin-compat` | `^7.0.0` |
| `eslint-plugin-html` | `^8.1.3` |
| `eslint-plugin-jsdoc` | `^65.0.0` |
| `globals` | `^17.0.0` |
| `jpeg-js` | `^0.4.4` |
| `jsdoc` | `^4.0.5` |
| `magic-string` | `^1.0.0` |
| `pngjs` | `^7.0.0` |
| `puppeteer` | `^25.0.0` |
| `rollup` | `^4.6.0` |
| `turndown` | `^7.2.2` |

## Panduan Kontribusi

Ringkasan dari `AGENTS.md` (pedoman untuk agen AI, yang juga memuat aturan umum repositori) dan `eslint.config.js`. `AGENTS.md` juga mengarahkan pembaca ke `.github/CONTRIBUTING.md` (termasuk bagian *AI Policy*) dan `.github/pull_request_template.md`; kedua berkas itu tidak disertakan dalam materi sehingga isinya tidak dirangkum di sini.

**Cakupan dan ekspektasi**

- Arahkan branch dan pull request ke `dev`.
- Selesaikan masalah nyata yang sudah direproduksi. Jangan mengirim perbaikan spekulatif.
- Buat diff sekecil mungkin; hindari refaktor gaya yang tidak terkait.
- Jangan commit `build/` maupun `docs/`: keduanya dibuat otomatis dan ditolak oleh CI pada pull request. Bila menjalankan `npm run build` secara lokal, buang perubahan pada `build/` sebelum commit.

**Gaya kode**

- Format MDCS: indentasi dengan tab, tanda kutip tunggal, spasi di dalam tanda kurung (`eslint.config.js`).
- JSDoc: gunakan `@return` (bukan `@returns`) dan `@augments` (bukan `@extends`), dengan tipe pada tag `@param` dan `@return`.
- Hindari alokasi per-frame pada jalur panas (render, math, update). Pakai ulang objek scratch tingkat modul seperti `_v1` dan `_m1`.
- Deklarasikan field di konstruktor dengan tipe yang konsisten.
- Jaga ukuran bundle dan kemampuan tree-shaking: hindari efek samping tingkat atas pada `src/`.

**Verifikasi sebelum mengirim**

```bash
npx eslint <path>          # lint berkas yang diubah
npm run lint               # lint inti
npm run test-unit          # uji unit inti
npm run test-unit-addons   # uji unit addon
npm test                   # lint + test-unit + test-unit-addons
npm run build && npm run test-treeshake   # saat mengubah src/ (kembalikan build/ sesudahnya)
npm run test-e2e-cov       # saat menambah atau menghapus contoh
```

Uji unit berada di `test/unit/` memakai QUnit dan harus mengimpor dari `src/`, bukan `build/` (ditegakkan oleh aturan ESLint).

**Pull request**: ikuti templat PR, tulis deskripsi singkat yang menyatakan masalah dan perbaikannya, dan rujuk isu terkait dengan `Related issue: #XXXX`.

## Keamanan

Jika menemukan kerentanan keamanan, laporkan secara privat dan jangan membukanya sebagai isu publik. Kirim email ke **hello@mrdoob.com** dengan menyertakan:

- deskripsi kerentanan dan dampaknya;
- cara mereproduksi masalah.

Proyek ini dipelihara oleh sukarelawan dengan upaya yang wajar, dan pelapor diminta memberi waktu 90 hari untuk perbaikan sebelum diungkap ke publik (lihat `SECURITY.md`).

## Lisensi

Proyek ini dirilis di bawah **Lisensi MIT**. Hak cipta © 2010-2026 three.js authors. Teks lengkap ada di berkas [LICENSE](LICENSE).

## Kontak dan Penulis

- Penulis (`package.json`): mrdoob
- Email untuk laporan keamanan (`SECURITY.md`): hello@mrdoob.com
- Isu dan bug: <https://github.com/mrdoob/three.js/issues>
- Beranda: <https://threejs.org/>

## Batasan Dokumen Ini

README ini hanya memakai materi yang diberikan. Hal-hal berikut tidak dapat dipastikan dari materi tersebut:

- Versi minimum Node.js dan sistem operasi yang didukung.
- Contoh kode membuat scene dan render (halaman `manual/pages/*.html` hanya terlihat sebagai daftar nama berkas).
- Isi folder `examples/`, `test/`, `docs/`, `build/`, `.github/`, dan `utils/build/` (dirujuk oleh `package.json`, `AGENTS.md`, atau skrip, tetapi tidak ada pada struktur folder yang diberikan).
- Isi `src/Three.WebGPU.js`, `src/Three.Nodes.js`, serta sebagian besar berkas di `devtools/`, `editor/js/`, dan `manual/`.
- Daftar `devDependencies` pada metadata paket terpotong di bagian "Metadata Paket" dari input, tetapi daftar lengkapnya terbaca dari `package.json` pada bagian kode sumber. Berkas `package-lock.json` hanya masuk sebagian, dan sebagian kode sumber dilewati karena melewati batas 150.000 karakter.