# axios

Promise based HTTP client for the browser and node.js.

![version](https://img.shields.io/badge/version-1.22.0-blue)
![license](https://img.shields.io/badge/license-MIT-green)

## Deskripsi

`axios` adalah HTTP client berbasis Promise untuk browser dan Node.js. Instance default diekspor dari `lib/axios.js` melalui `index.js`. Build browser menggunakan adapter XHR atau Fetch; Node menggunakan adapter HTTP/HTTPS. Pemilihan platform berada di `lib/platform/`.

- Nama paket: `axios`
- Versi: `1.22.0`
- Lisensi: MIT
- Repository: https://github.com/axios/axios.git
- Homepage: https://axios-http.com
- Bugs: https://github.com/axios/axios/issues

## Instalasi

Repositori menggunakan `ignore-scripts=true` pada `.npmrc`, dan CI juga memakai `npm ci --ignore-scripts`.

```bash
npm ci
```

Jika git hooks dibutuhkan setelah instalasi baru:

```bash
npm rebuild husky && npx husky
```

Prasyarat pengembangan (dari `AGENTS.md`):
- Browser tests memerlukan Playwright: `npx playwright install` (lokal) atau `npx playwright install --with-deps` (CI).
- Type compatibility diuji dengan TypeScript 4.9 (`tests/module/cjs`) dan TypeScript 5.x (`tests/module/esm`).

> Catatan: versi runtime Node/Bun/Deno yang didukung tidak dapat dipastikan dari materi yang diberikan; `AGENTS.md` merujuk pada `.github/workflows/run-ci.yml` yang tidak disertakan.

## Penggunaan

Ekspor default dan named exports dari `index.js`:

```js
import axios, {
  create,
  Axios,
  AxiosError,
  CanceledError,
  isCancel,
  CancelToken,
  VERSION,
  all,
  Cancel,
  isAxiosError,
  spread,
  toFormData,
  AxiosHeaders,
  HttpStatusCode,
  formToJSON,
  getAdapter,
  mergeConfig,
} from 'axios';
```

Membuat instance baru:

```js
const instance = axios.create({
  baseURL: 'https://api.example.com',
});
```

Mendaftarkan interceptor:

```js
instance.interceptors.request.use((config) => config);
instance.interceptors.response.use((response) => response);
```

> Contoh pemanggilan method (`get`, `post`, dsb.) tidak disertakan secara eksplisit dalam materi kode sumber yang diberikan; method tersebut hanya terlihat pada deklarasi tipe (`index.d.cts`: `getUri`, `request`, `get`, `delete`, `head`, `options`, `post`, `put`, `patch`, `postForm`, `putForm`, `patchForm`, `query`).

### Perintah CLI / Skrip

Dari `package.json`:

| Perintah | Keterangan |
| --- | --- |
| `npm run build` | Build artefak publik (`gulp clear` lalu Rollup) |
| `npm run lint` | Lint `lib/**/*.js` |
| `npm run fix` | ESLint dengan `--fix` |
| `npm test` | Menjalankan `test:vitest` |
| `npm run test:vitest:unit` | Unit test |
| `npm run test:vitest:browser` | Browser test |
| `npm run test:vitest:browser:headless` | Browser test headless (paritas CI) |
| `npm run test:vitest:watch` | Vitest watch mode |
| `npm start` | Menjalankan `node ./sandbox/server.js` |

Sandbox server berjalan pada `localhost:3000` dan menyajikan `/index.html`, `/axios.js`, `/axios.js.map`, serta endpoint `/api`.

## Fitur Utama

Berdasarkan kode sumber dan deklarasi tipe:

- HTTP client berbasis Promise untuk browser dan Node.js.
- Adapter: `xhr`, `http`, `fetch` (preferensi default `['xhr', 'http', 'fetch']`, dipilih berdasarkan kapabilitas).
- Interceptor request dan response (`InterceptorManager`), dengan dukungan `synchronous` dan `runWhen` pada request interceptor.
- Transformasi request/response (`transformRequest`, `transformResponse`).
- Pembatalan request melalui `CancelToken` (legacy) dan `AbortSignal`.
- `AxiosHeaders` untuk normalisasi header yang case-insensitive.
- `AxiosError` dengan kode error terstandardisasi.
- `HttpStatusCode` enum.
- Serialisasi otomatis: JSON, `multipart/form-data`, `application/x-www-form-urlencoded`.
- Dukungan `FormData`, `URLSearchParams`, `Blob`, stream, `ArrayBuffer`, `Buffer`.
- Proxy (termasuk pembacaan dari environment), `NO_PROXY`, `beforeRedirect`, `socketPath`.
- XSRF protection (`xsrfCookieName`, `xsrfHeaderName`).
- Timeout, `maxContentLength`, `maxBodyLength`.
- HTTP/2 sessions (`lib/helpers/Http2Sessions.js`).
- Dukungan decompression (termasuk zstd pada Node HTTP adapter berdasarkan `CHANGELOG.md`).

## Konfigurasi Default

Dari `lib/defaults/index.js`:

| Opsi | Nilai default |
| --- | --- |
| `timeout` | `0` |
| `xsrfCookieName` | `XSRF-TOKEN` |
| `xsrfHeaderName` | `X-XSRF-TOKEN` |
| `maxContentLength` | `-1` |
| `maxBodyLength` | `-1` |
| `adapter` | `['xhr', 'http', 'fetch']` |
| `validateStatus` | `status >= 200 && status < 300` |
| Header `Accept` | `application/json, text/plain, */*` |

## Kode Error

Dari `AGENTS.md` dan `index.d.cts`, kode error pada `AxiosError` meliputi:

`ERR_BAD_OPTION_VALUE`, `ERR_BAD_OPTION`, `ECONNABORTED`, `ETIMEDOUT`, `ECONNREFUSED`, `ERR_NETWORK`, `ERR_FR_TOO_MANY_REDIRECTS`, `ERR_DEPRECATED`, `ERR_BAD_RESPONSE`, `ERR_BAD_REQUEST`, `ERR_CANCELED`, `ERR_NOT_SUPPORT`, `ERR_INVALID_URL`, `ERR_FORM_DATA_DEPTH_EXCEEDED`.

## Arsitektur

Struktur folder utama:

| Path | Peran |
| --- | --- |
| `index.js` | Entry ESM publik; re-export instance default |
| `lib/axios.js` | Pembuatan instance default |
| `lib/core/` | Logika domain: `Axios`, `AxiosError`, `AxiosHeaders`, `InterceptorManager`, `mergeConfig`, `dispatchRequest`, dll. |
| `lib/adapters/` | I/O: `adapters.js`, `fetch.js`, `http.js`, `xhr.js` |
| `lib/platform/` | Pemilihan platform (`node`, `browser`, `common`) |
| `lib/helpers/` | Helper generik dan reusable |
| `lib/cancel/` | `CanceledError`, `CancelToken`, `isCancel` |
| `lib/defaults/` | Konfigurasi default dan `transitional` |
| `scripts/` | Skrip build/benchmark |
| `sandbox/` | Server dan client untuk pengujian lokal |
| `index.d.ts` / `index.d.cts` | Deklarasi tipe ESM dan CJS |

Siklus hidup request (dari `AGENTS.md`):

1. Pengguna memanggil `axios()` atau method alias.
2. Default instance digabung dengan config request via `mergeConfig`.
3. Request interceptor dijalankan (LIFO secara default; FIFO jika `transitional.legacyInterceptorReqResOrdering: false`).
4. `transformRequest` diterapkan.
5. Adapter dipilih via `lib/adapters/adapters.js`.
6. Adapter melakukan request HTTP.
7. `transformResponse` diterapkan.
8. Response interceptor dijalankan (FIFO).
9. Promise diselesaikan dengan `AxiosResponse` atau ditolak dengan `AxiosError`.

## Dependensi

Runtime dependencies (dari `package.json`):

- `follow-redirects` `^1.16.2`
- `form-data` `^4.0.6`
- `https-proxy-agent` `^5.0.1`

Dev dependencies mencakup antara lain `@babel/core`, `@commitlint/cli`, `eslint`, `vitest`, `@vitest/browser`, `playwright`, `rollup`, `gulp`, `husky`, `lint-staged`, `prettier`, `typescript`.

## Kontribusi

Panduan kontributor utama berada di `AGENTS.md`, bersama `CONTRIBUTING.md`, `COLLABORATOR_GUIDE.md`, `CODE_OF_CONDUCT.md`, dan `SECURITY.md`.

Poin penting dari `AGENTS.md`:

- PR yang dibuat atau diperbarui dengan bantuan AI wajib diberi label `ai-assisted`.
- Setiap PR wajib menambah/memperbarui entri di `PRE_RELEASE_CHANGELOG.md`, kecuali PR persiapan rilis otomatis.
- Bug fix wajib menyertakan regression test.
- Untuk perubahan runtime: jalankan `npm run lint`, `npm run build`, dan `npm run test:vitest:unit`; perubahan adapter/browser juga memerlukan `npm run test:vitest:browser:headless`.
- Jangan mengedit `dist/` secara manual.
- Jangan menambah dependensi runtime baru tanpa diskusi.
- Gunakan `AxiosError` untuk kegagalan yang berasal dari axios, bukan `Error` mentah.
- Jaga konsistensi antara ekspor runtime, `index.d.ts`, dan `index.d.cts`.

Layout test (dari `AGENTS.md`): `tests/unit/**/*.test.js`, `tests/browser/**/*.browser.test.js`, `tests/smoke/esm/**/*.smoke.test.js`, `tests/smoke/cjs/**/*.smoke.test.cjs`.

## Keamanan

Kebijakan keamanan berada di `SECURITY.md`:

- Versi yang didukung: `0.x.x` dan `1.x.x`.
- Jangan melaporkan kerentanan melalui issue GitHub publik; gunakan [security advisory](https://github.com/axios/axios/security).
- Tarball npm dipublikasikan dari GitHub Actions dengan provenance attestation; verifikasi dengan `npm audit signatures`.
- Komitmen resolusi dan pengungkapan publik dalam 60 hari kalender.
- Threat model tersedia di `THREATMODEL.md`.

## Lisensi

MIT. Lihat `LICENSE` — Copyright (c) 2014-present Matt Zabriskie & Collaborators.

## Penulis dan Kontributor

- Author: Matt Zabriskie
- Kontributor tercatat dalam `package.json` antara lain: Jay, Matt Zabriskie, Dmitriy Mozgovoy, Nick Uraltsev, Emily Morehouse, Rubén Norte, Justin Beckwith, Martti Laine, Xianming Zhong, Shaan Majid, Remco Haszing, Willian Agostini, Rikki Gibson.
- Daftar lengkap: `CONTRIBUTORS.md`.

## Ekosistem

Daftar library terkait tersedia di `ECOSYSTEM.md`, mencakup kategori General, API clients, Logging and debugging, React and redux, dan Unit testing.

## Badges

Dari `package.json` dan metadata: versi npm (`1.22.0`), lisensi (MIT), serta tautan homepage dan repository. Badge lain (mis. coverage, build status) tidak dapat dipastikan dari materi yang diberikan.