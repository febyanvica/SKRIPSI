# three.js

**JavaScript 3D library** — Pustaka JavaScript lintas browser untuk membuat grafis 3D menggunakan WebGL dan WebGPU.

- **Versi**: 0.187.0
- **Lisensi**: MIT
- **Penulis**: mrdoob
- **Homepage**: https://threejs.org/
- **Repository**: https://github.com/mrdoob/three.js
- **Pelaporan Bug**: https://github.com/mrdoob/three.js/issues

## Ringkasan

Three.js adalah pustaka JavaScript lintas browser untuk membuat grafis 3D menggunakan WebGL dan WebGPU. Pustaka ini mendukung berbagai fitur terkait realitas virtual (VR), realitas tertambah (AR), WebAudio, canvas, SVG, dan HTML5.

> Dokumentasi lengkap untuk LLM tersedia di: https://threejs.org/docs/llms.txt
> Dokumentasi inline lengkap termasuk TSL: https://threejs.org/docs/llms-full.txt

## Fitur

Berdasarkan metadata paket (`keywords`), three.js mendukung:

- Rendering 3D dengan **WebGL**, **WebGL2**, dan **WebGPU**
- **Virtual Reality (VR)** dan **Augmented Reality (AR)** melalui WebXR
- **WebAudio** untuk audio posisional
- Rendering berbasis **Canvas**, **SVG**, dan **HTML5**
- Sistem node **TSL** (Three Shading Language)

## Instalasi

### Melalui NPM

```bash
npm install three
```

### Impor ES Module

```js
import * as THREE from 'three';
```

### Impor CommonJS

```js
const THREE = require('three');
```

### Impor Spesifik

Berdasarkan konfigurasi `exports` di `package.json`:

```js
// Modul utama
import * as THREE from 'three';

// WebGPU build
import * as THREE from 'three/webgpu';

// TSL (Three Shading Language)
import * as TSL from 'three/tsl';

// Addons (controls, loaders, post-processing, dll.)
import { OrbitControls } from 'three/addons';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

// Akses langsung ke source
import { Scene } from 'three/src/Three.Core.js';
```

> **Catatan**: Detail instruksi instalasi lanjutan dan contoh penggunaan spesifik tidak dapat dipastikan dari kode sumber yang diberikan pada bagian ini.

## Konfigurasi Paket

| Properti | Nilai |
|---|---|
| `name` | `three` |
| `version` | `0.187.0` |
| `type` | `module` |
| `main` | `./build/three.cjs` |
| `module` | `./build/three.module.js` |
| `sideEffects` | `./src/nodes/**/*` |

### Dukungan Browser (Browserslist)

```
> 1%, not dead, not ie 11, not op_mini all
```

## Struktur Repositori

```
├── devtools/       # Ekstensi DevTools
├── editor/         # Editor three.js berbasis web
├── files/          # Aset statis
├── manual/         # Dokumentasi manual & tutorial
│   └── pages/      # Halaman tutorial (HTML)
├── src/            # Kode inti pustaka
│   ├── animation/  # Sistem animasi
│   ├── audio/      # WebAudio
│   ├── cameras/    # Camera (Perspective, Orthographic, Cube, Stereo, Array)
│   ├── core/       # BufferGeometry, Object3D, Raycaster, Uniform, dll.
│   ├── extras/     # PMREMGenerator, ShapeUtils, DataUtils, dll.
│   ├── geometries/ # Box, Sphere, Cylinder, Torus, Extrude, dll.
│   ├── helpers/    # ArrowHelper, AxesHelper, GridHelper, dll.
│   ├── lights/     # Ambient, Directional, Point, Spot, Hemisphere, RectArea, dll.
│   ├── loaders/    # AnimationLoader, AudioLoader, TextureLoader, GLTF (via addons), dll.
│   ├── materials/  # MeshBasic, Standard, Physical, Toon, Shader, RawShader, dll.
│   ├── math/       # Vector2/3/4, Matrix3/4, Quaternion, Color, Euler, dll.
│   ├── nodes/      # Sistem node TSL
│   ├── objects/    # Mesh, InstancedMesh, BatchedMesh, SkinnedMesh, LOD, Sprite, dll.
│   ├── renderers/  # WebGLRenderer, WebGPU, WebXR, RenderTarget
│   ├── scenes/     # Scene, Fog, FogExp2
│   └── textures/   # Texture, CubeTexture, VideoTexture, DataTexture, dll.
├── tsl/            # Dokumentasi & panduan TSL
├── utils/          # Skrip utilitas (server, build, changelog, llms)
├── AGENTS.md       # Panduan untuk agen AI
├── SECURITY.md     # Kebijakan keamanan
├── LICENSE         # Lisensi MIT
└── package.json
```

## NPM Scripts

| Perintah | Deskripsi |
|---|---|
| `npm start` / `npm run dev` | Menjalankan server pengembangan di port 8080 |
| `npm run build` | Build pustaka dengan Rollup |
| `npm run preview` | Build preview |
| `npm test` | Menjalankan `lint`, `test-unit`, dan `test-unit-addons` |
| `npm run lint` | Lint kode inti (`src/`) |
| `npm run lint-fix` | Lint dan perbaiki otomatis di semua direktori |
| `npm run test-unit` | Unit test inti (Puppeteer headless) |
| `npm run test-unit-addons` | Unit test untuk addons |
| `npm run test-e2e` | End-to-end test |
| `npm run test-e2e-webgpu` | E2E test khusus WebGPU |
| `npm run test-treeshake` | Verifikasi tree-shaking |
| `npm run build-docs` | Build dokumentasi JSDoc + LLMs |
| `npm run build-llms` | Build dokumentasi LLM |
| `npm run make-tsl-reference` | Generate referensi TSL |

Server pengembangan (`utils/server.js`) mendukung:
- Directory listing otomatis
- MIME type untuk berbagai format (`.html`, `.js`, `.glb`, `.gltf`, `.hdr`, `.exr`, `.ktx2`, `.wasm`, dll.)
- HTTP Range request (streaming parsial)
- Fallback otomatis ke `index.html` untuk direktori
- Deteksi port alternatif jika port utama terpakai

## Kontribusi & Panduan Agen AI

Lihat `AGENTS.md` dan `.github/CONTRIBUTING.md` untuk panduan lengkap. Poin penting:

- **Target branch**: `dev`
- **Jangan commit `build/` atau `docs/`** — keduanya dihasilkan otomatis dan ditolak oleh CI.
- **Gaya kode**: Format MDCS — tab untuk indentasi, kutip tunggal, spasi di dalam tanda kurung/siku.
- **JSDoc**: Gunakan `@return` (bukan `@returns`), `@augments` (bukan `@extends`).
- **Performa**: Hindari alokasi per-frame di hot path; gunakan objek scratch berscope modul (contoh: `_v1`, `_m1`).
- **Ukuran bundle**: Jaga `src/` tetap ringkas dan bebas side-effect tingkat atas yang tidak disengaja.

### Verifikasi Sebelum PR

```bash
npx eslint <path>          # Lint file yang diubah
npm run test-unit          # Unit test inti
npm run test-unit-addons   # Unit test addons
npm run test               # Lint + semua unit test
npm run build && npm run test-treeshake  # Verifikasi build & tree-shaking
npm run test-e2e-cov       # Verifikasi cakupan contoh
```

## Kebijakan Keamanan

Jika Anda menemukan kerentanan keamanan, **jangan** membukanya sebagai issue publik. Kirimkan laporan secara pribadi ke:

📧 **hello@mrdoob.com**

Sertakan:
- Deskripsi kerentanan dan dampaknya
- Cara mereproduksi masalah

Mohon berikan waktu **90 hari** sebelum mengungkapkan secara publik. Lihat `SECURITY.md` untuk detail.

## Lisensi

Dilisensikan di bawah **MIT License**.

```
Copyright © 2010-2026 three.js authors
```

Lihat file `LICENSE` untuk teks lisensi lengkap.

---

> **Catatan**: Informasi mengenai contoh penggunaan mendalam, API reference per-kelas, dan panduan instalasi lanjutan tidak dapat dipastikan dari kode sumber yang tersedia pada bagian ini. Silakan merujuk ke https://threejs.org/docs/ untuk dokumentasi API lengkap.