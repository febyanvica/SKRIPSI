# axios

> Promise based HTTP client for the browser and node.js

`axios` adalah HTTP client berbasis Promise yang berjalan di **browser** maupun **Node.js**. Satu API yang sama digunakan lintas runtime: di browser permintaan dieksekusi melalui adapter **XHR** atau **Fetch**, sedangkan di Node melalui adapter **HTTP/HTTPS**. Pemilihan platform dilakukan lewat `lib/platform/`, dan pemilihan adapter dilakukan berdasarkan *capability detection*, bukan nama environment.

- Versi paket (dari `package.json`): **1.22.0**
- Lisensi: **MIT**
- Homepage: <https://axios-http.com>
- Repositori: <https://github.com/axios/axios>
- Bug tracker: <https://github.com/axios/axios/issues>

> Catatan: `CHANGELOG.md` yang disertakan dalam materi ini berhenti pada entri **v1.21.0 (21 Oktober 2026)**, sementara `package.json` sudah berada di **1.22.0**. Rincian perubahan 1.22.0 tidak dapat dipastikan dari kode sumber.

---

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Instalasi](#instalasi)
- [Prasyarat](#prasyarat)
- [Cara Penggunaan](#cara-penggunaan)
- [Konfigurasi](#konfigurasi)
- [Interceptor](#interceptor)
- [Pembatalan (Cancellation)](#pembatalan-cancellation)
- [Penanganan Error](#penanganan-error)
- [TypeScript](#typescript)
- [Arsitektur](#arsitektur)
- [Skrip npm & Pengembangan](#skrip-npm--pengembangan)
- [Pengujian](#pengujian)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Keamanan](#keamanan)
- [Metadata Paket](#metadata-paket)
- [Ekosistem](#ekosistem)
- [Penulis & Kontributor](#penulis--kontributor)
- [Badges](#badges)
- [Lisensi](#lisensi)

---

## Fitur Utama

Berdasarkan kode sumber (`lib/`, `index.js`, `index.d.ts`, `index.d.cts`) dan `CHANGELOG.md`:

- **API berbasis Promise** dengan method alias: `request`, `get`, `delete`, `head`, `options`, `post`, `put`, `patch`, `postForm`, `putForm`, `patchForm`, `query`, serta `getUri`.
- **Tiga adapter bawaan**: `xhr`, `http`, dan `fetch`. Preferensi default: `['xhr', 'http', 'fetch']`, dengan seleksi kapabilitas di `lib/adapters/adapters.js` (`axios.getAdapter`).
- **Instance & defaults**: `axios.create()`, `axios.mergeConfig()`, defaults per-instance dan per-method (`headers.common`, `headers[method]`).
- **Interceptor** request & response (`InterceptorManager`), mendukung `synchronous` dan `runWhen` pada request interceptor.
- **Transformasi data**: `transformRequest` / `transformResponse` bawaan (JSON, `FormData`, `URLSearchParams`, `ArrayBuffer`/`Buffer`/`Stream`/`File`/`Blob`/`ReadableStream`, form-urlencoded, multipart).
- **Header class `AxiosHeaders`**: normalisasi case-insensitive, `set/get/has/delete/clear/normalize/concat/toJSON/toString`, iterable, accessor khusus (`setContentType`, `getContentLength`, `setAuthorization`, `getSetCookie`, dll.), serta parser parameter RFC-style opt-in `AxiosHeaders.parseParameters()`.
- **Pembatalan ganda**: `CancelToken` (legacy) dan `AbortSignal` (modern) didukung bersamaan, termasuk komposisi sinyal (`composeSignals`) dan pembatalan di tengah pembacaan body.
- **Progress event** upload & download (`AxiosProgressEvent`: `loaded`, `total`, `progress`, `bytes`, `rate`, `estimated`, `lengthComputable`) melalui `progressEventReducer` / `speedometer`.
- **Proteksi ukuran & timeout**: `timeout`, `maxContentLength`, `maxBodyLength`, `validateStatus`, serta `signal`.
- **Dukungan FormData / multipart** lintas runtime: `toFormData`, `formDataToJSON` (`axios.formToJSON`), `formDataToBlob`, `formDataToStream`, `createMultipartBody`, `setFormDataHeaders`.
- **Fitur Node**: proxy (`proxy`, `proxyFromEnv`, `shouldBypassProxy`/`NO_PROXY`), `socketPath` + allowlist `allowedSocketPaths`, `beforeRedirect`, `httpsAgent`, HTTP/2 session pooling (`Http2Sessions`), dekompresi gzip/deflate/brotli/**zstd** (`ZlibHeaderTransformStream`), dukungan `data:` URL (`fromDataURI`).
- **Fitur browser**: XSRF (`xsrfCookieName`, `xsrfHeaderName`, `withXSRFToken`), `withCredentials`, resolusi same-origin, Cookie Store async untuk XSRF bila tersedia.
- **Utilitas error terstandar**: `AxiosError` dengan kode konstan, `AxiosError.from()`, `isAxiosError`, `isCancel`, `CanceledError`.
- **Timing respons**: `response.duration` (milidetik, termasuk pada `error.response` bila ada) — mengukur eksekusi adapter, tidak termasuk interceptor/transform.
- **Enum `HttpStatusCode`** lengkap (100–526, termasuk status Cloudflare 520–526).
- **Distribusi ganda**: ESM (`index.js`), CJS Node (`dist/node/axios.cjs`), CJS browser (`dist/browser/axios.cjs`), bundle ESM browser (`dist/esm/axios.js`), serta UMD/global `dist/axios.js` & `dist/axios.min.js`.
- **Typing resmi** untuk ESM (`index.d.ts`) dan CJS (`index.d.cts`), termasuk generic pada params (`AxiosRequestConfig<D, P>`).
- **`sideEffects: false`** untuk tree-shaking.

---

## Instalasi

```bash
npm install axios
```

Karena ekosistem repositori ini adalah NPM, perintah lain yang setara:

```bash
# alternatif umum
yarn add axios
pnpm add axios
```

> Hanya perintah `npm install axios` yang selaras dengan metadata `package.json` (ekosistem NPM); perintah yarn/pnpm di atas adalah alternatif generik dan tidak tercatat eksplisit dalam kode sumber.

### Penggunaan di browser via CDN

Field `jsdelivr` dan `unpkg` pada `package.json` sama-sama menunjuk ke `dist/axios.min.js`:

```html
<script src="https://cdn.jsdelivr.net/npm/axios@1.22.0/dist/axios.min.js"></script>
<!-- atau -->
<script src="https://unpkg.com/axios@1.22.0/dist/axios.min.js"></script>
```

> URL lengkap CDN tidak tertulis literal di dalam materi; URL di atas disusun dari field `jsdelivr`/`unpkg` + nama & versi paket.

### Instalasi untuk pengembangan repositori

```bash
git clone https://github.com/axios/axios.git
cd axios
npm ci --ignore-scripts
```

Repositori memiliki `.npmrc` dengan `ignore-scripts=true`. **Jangan** menghapus pengaturan tersebut. Bila git hooks dibutuhkan setelah fresh install:

```bash
npm rebuild husky && npx husky
```

Untuk menjalankan test browser secara lokal, Playwright perlu diinstal lebih dulu:

```bash
npx playwright install            # lokal
npx playwright install --with-deps # CI
```

---

## Prasyarat

| Kebutuhan | Keterangan |
| --- | --- |
| Runtime | Node.js (adapter `http`), browser (adapter `xhr`/`fetch`). Bun dan Deno diuji melalui smoke test (`tests/smoke/bun`, `tests/smoke/deno`). |
| Versi Node minimum | **Tidak dapat dipastikan dari kode sumber** (tidak ada field `engines` pada `package.json`). `CHANGELOG.md` menyebut penambahan **Node 26** ke matriks CI dan publishing memakai npm bawaan Node.js 26. |
| TypeScript (konsumen) | Header `index.d.ts` menyebut `// TypeScript Version: 4.7`. Uji kompatibilitas: `tests/module/cjs` dengan TypeScript **4.9**, `tests/module/esm` dengan TypeScript **5.x**. |
| TypeScript (dev repo) | `typescript: ^7.0.2` (devDependency). |
| Sistem operasi | Tidak dibatasi secara eksplisit; CI/test mencakup kasus Win32 (pipe tests) menurut `CHANGELOG.md`. |
| Tooling tambahan untuk kontribusi | Git, npm, Playwright (test browser), opsional Deno & Bun untuk smoke test lintas runtime. |

---

## Cara Penggunaan

### ESM (default)

```js
import axios from 'axios';

const { data } = await axios.get('https://api.example.com/users');
console.log(data);
```

### Named export

`index.js` mengekspor ulang properti statis instance default sebagai named export:

```js
import {
  create,
  Axios,
  AxiosError,
  CanceledError,
  Cancel,
  CancelToken,
  isCancel,
  isAxiosError,
  spread,
  all,
  toFormData,
  formToJSON,
  AxiosHeaders,
  HttpStatusCode,
  getAdapter,
  mergeConfig,
  VERSION,
} from 'axios';

console.log(VERSION);
```

### CommonJS (Node)

```js
const axios = require('axios'); // resolves to ./dist/node/axios.cjs

axios
  .get('https://api.example.com/users')
  .then((res) => console.log(res.data))
  .catch((err) => console.error(err.code));
```

### GET dengan params & timeout

```js
const res = await axios.get('/api', {
  params: { q: 'axios', page: 2 },
  timeout: 5000,
  headers: { Accept: 'application/json' },
});
```

### POST JSON

```js
const res = await axios.post('/api', {
  name: 'axios',
  kind: 'http-client',
});
```

Objek plain otomatis diserialisasi ke JSON dan `Content-Type: application/json` di-set oleh `transformRequest` bawaan.

### POST form-urlencoded

```js
const params = new URLSearchParams({ grant_type: 'client_credentials' });
await axios.post('/token', params); // Content-Type: application/x-www-form-urlencoded;charset=utf-8
```

### Multipart / FormData

```js
const form = new FormData();
form.append('file', new Blob(['hello']), 'hello.txt');
form.append('note', 'upload contoh');

await axios.post('/upload', form, {
  onUploadProgress: (e) => {
    console.log(e.loaded, e.total, e.progress, e.rate);
  },
});
```

Shortcut yang tersedia: `axios.postForm`, `axios.putForm`, `axios.patchForm`.

### Stream (Node)

```js
const res = await axios.get('https://example.com/big.file', {
  responseType: 'stream',
  onDownloadProgress: (e) => console.log(e.loaded, e.bytes),
});

res.data.pipe(process.stdout);
console.log('durasi adapter (ms):', res.duration);
```

### Instance kustom

```js
const api = axios.create({
  baseURL: 'https://api.example.com/v1',
  timeout: 10_000,
  headers: { Authorization: `Bearer ${process.env.TOKEN}` },
});

await api.get('/users');
```

### Method QUERY

```js
await axios.query('/search', { filter: { active: true } });
```

### Basic auth

```js
await axios.get('/private', {
  auth: { username: 'user', password: 'p@ss' },
});

// Username Unicode (UTF-8) untuk XHR/Fetch — opt-in, default false
await axios.get('/private', {
  auth: { username: 'pengguna-é', password: 'rahasia' },
  transitional: { encodeBasicAuthUsername: true },
});
```

### Proxy & socket path (Node)

```js
await axios.get('https://example.com', {
  proxy: { host: '127.0.0.1', port: 8080, auth: { username: 'u', password: 'p' } },
});

// Unix domain socket dengan allowlist
await axios.get('http://unix/info', {
  socketPath: '/var/run/app.sock',
  allowedSocketPaths: ['/var/run/app.sock'],
});
```

> `proxy` adalah opsi khusus Node.js (dicatat demikian pada dokumentasi advanced di `CHANGELOG.md`).

### Header dengan `AxiosHeaders`

```js
import { AxiosHeaders } from 'axios';

const headers = AxiosHeaders.from('Content-Type: text/plain\nX-Trace: 1');
headers.set('X-Request-Id', 'abc');
headers.getContentType();            // 'text/plain'
headers.get('set-cookie');           // nilai header
headers.getSetCookie();              // selalu string[]
headers.toJSON(true);                // Record<string, string>

// Parser parameter RFC-style (opt-in)
headers.set('Content-Disposition', 'attachment; filename="a b.txt"');
headers.get('content-disposition', AxiosHeaders.parseParameters);
```

### Utilitas

```js
// Buat URL final tanpa mengirim request
const uri = axios.getUri({ url: '/users', params: { id: 1 } });

// Gabungkan konfigurasi
const merged = axios.mergeConfig({ timeout: 1000 }, { timeout: 5000 });

// FormData -> objek JSON
const json = axios.formToJSON(new FormData(document.querySelector('form')));

// Objek -> FormData
const fd = axios.toFormData({ a: 1, b: [2, 3] });

// Pilih adapter secara eksplisit
const adapter = axios.getAdapter(['fetch', 'http']);

// Paralel + spread
await axios.all([axios.get('/a'), axios.get('/b')]).then(
  axios.spread((a, b) => console.log(a.status, b.status))
);
```

### Menjalankan sandbox lokal

`sandbox/server.js` menyajikan `sandbox/client.html`, `dist/axios.js`, dan endpoint echo `POST/GET /api` di port **3000**:

```bash
npm run build   # sandbox memuat ../dist/axios.js
npm start       # node ./sandbox/server.js -> http://localhost:3000
```

Endpoint `/api` mengembalikan JSON berisi `url`, `method`, `headers`, dan `data` hasil parse body.

---

## Konfigurasi

Nilai default dari `lib/defaults/index.js`:

```js
{
  transitional: transitionalDefaults,
  adapter: ['xhr', 'http', 'fetch'],
  transformRequest: [ /* ... */ ],
  transformResponse: [ /* ... */ ],
  timeout: 0,                       // 0 = tanpa timeout
  xsrfCookieName: 'XSRF-TOKEN',
  xsrfHeaderName: 'X-XSRF-TOKEN',
  maxContentLength: -1,
  maxBodyLength: -1,
  env: { FormData: platform.classes.FormData, Blob: platform.classes.Blob },
  validateStatus: (status) => status >= 200 && status < 300,
  headers: {
    common: {
      Accept: 'application/json, text/plain, */*',
      'Content-Type': undefined
    }
    // + entri kosong per method dari lib/core/methodList.js
  }
}
```

Opsi yang dipastikan keberadaannya dari kode/typing/changelog:

| Opsi | Catatan |
| --- | --- |
| `url`, `method`, `baseURL` | `baseURL` digabung melalui `buildFullPath`/`combineURLs`; `baseURL` **bukan** batas keamanan path. |
| `headers` | Objek plain, null-prototype map, atau `AxiosHeaders`. Sejak v1.21.0 hanya bentuk tersebut yang diperlakukan sebagai `common`/defaults per-method; instance class custom menjadi header literal. |
| `params`, `paramsSerializer` | `paramsSerializer.encode` (RFC 3986 ketat), `paramsSerializer.serialize`, `dots`, `metaTokens`, `indexes`, `maxDepth`. Parameter sirkular → `ERR_BAD_OPTION_VALUE`. |
| `data`, `formSerializer` | Serialisasi form: `visitor`, `dots`, `metaTokens`, `indexes`, `maxDepth`, `Blob`. |
| `timeout`, `timeoutErrorMessage` | `clarifyTimeoutError` membedakan `ETIMEDOUT`/`ECONNABORTED`. |
| `signal`, `cancelToken` | Dua jalur pembatalan didukung bersamaan. |
| `responseType` | `'arraybuffer' \| 'blob' \| 'document' \| 'json' \| 'text' \| 'stream' \| 'formdata'`. |
| `responseEncoding` | mis. `'utf-8'`, `'base64'`, `'latin1'`, `'hex'`, `'base64url'`, `'utf16le'`, dll. |
| `validateStatus` | `null` = terima semua status. `undefined` diperlakukan seperti opsi dihilangkan bila `transitional.validateStatusUndefinedResolves: true`. |
| `maxContentLength`, `maxBodyLength` | Ditegakkan di adapter HTTP **dan** Fetch (sejak 1.16.0), termasuk respons stream. |
| `onUploadProgress`, `onDownloadProgress` | Menerima `AxiosProgressEvent`. |
| `auth` | `{ username, password }`. |
| `proxy`, `socketPath`, `allowedSocketPaths` | Node. `allowedSocketPaths` menolak path di luar allowlist dengan `ERR_BAD_OPTION_VALUE`. |
| `httpAgent`, `httpsAgent`, `beforeRedirect`, `maxRedirects` | Node; header sensitif dibuang pada redirect cross-origin. |
| `withCredentials`, `withXSRFToken`, `xsrfCookieName`, `xsrfHeaderName` | Browser; hanya `withXSRFToken === true` yang memaksa pengiriman token cross-origin. |
| `adapter` | Nama (`'xhr' \| 'http' \| 'fetch'`), fungsi `AxiosAdapter`, atau array prioritas. |
| `parseReviver` | Diteruskan ke `JSON.parse` pada `transformResponse` (mendukung `context.source` ES2023). |
| `transitional` | Lihat tabel di bawah. |

### `transitional`

| Flag | Default | Keterangan |
| --- | --- | --- |
| `silentJSONParsing` | — | Parsing JSON gagal tidak melempar bila tidak strict. |
| `forcedJSONParsing` | — | Paksa parse JSON meski `responseType` tidak di-set. |
| `clarifyTimeoutError` | — | Bedakan timeout koneksi vs respons. |
| `legacyInterceptorReqResOrdering` | — | `false` → request interceptor FIFO (default LIFO). |
| `advertiseZstdAcceptEncoding` | — | Menyertakan `zstd` pada `Accept-Encoding` (Node HTTP). |
| `validateStatusUndefinedResolves` | — | `validateStatus: undefined` dianggap tidak di-set. |
| `encodeBasicAuthUsername` | `false` | Username Basic auth UTF-8 pada XHR/Fetch. |

> Nilai default tiap flag `transitional` berada di `lib/defaults/transitional.js` yang isinya tidak disertakan penuh dalam materi — tidak dapat dipastikan dari kode sumber.

---

## Interceptor

```js
const api = axios.create();

const reqId = api.interceptors.request.use(
  (config) => {
    config.headers.set('X-Started-At', Date.now());
    return config;
  },
  (error) => Promise.reject(error),
  { synchronous: true, runWhen: (config) => config.method === 'get' }
);

const resId = api.interceptors.response.use(
  (response) => response,
  (error) => Promise.reject(error)
);

api.interceptors.request.eject(reqId);
api.interceptors.response.eject(resId);
```

Urutan eksekusi (dari `AGENTS.md`):

- Request interceptor: **last-registered-first (LIFO)** secara default; `transitional.legacyInterceptorReqResOrdering: false` mengubahnya menjadi **FIFO**.
- Response interceptor: **first-registered-first (FIFO)**.
- Hanya request interceptor yang mendukung `synchronous: true` dan `runWhen`.

---

## Pembatalan (Cancellation)

```js
// Modern: AbortController
const controller = new AbortController();
const p = axios.get('/slow', { signal: controller.signal });
controller.abort();

try {
  await p;
} catch (err) {
  if (axios.isCancel(err)) console.log('dibatalkan:', err.message);
}
```

```js
// Legacy: CancelToken
const source = axios.CancelToken.source();
axios.get('/slow', { cancelToken: source.token });
source.cancel('terlalu lama');
```

Aturan internal: pembatalan harus bekerja pada semua tahap lifecycle (termasuk saat body sedang dibaca) dan listener sinyal selalu dilepas saat settle/cancel untuk mencegah kebocoran memori.

---

## Penanganan Error

```js
try {
  await axios.get('/not-found');
} catch (err) {
  if (axios.isAxiosError(err)) {
    console.log(err.code, err.status, err.config?.url);
    console.log(err.response?.status, err.response?.duration);
    console.log(err.toJSON());
  }
}
```

Kode kanonik pada `lib/core/AxiosError.js`:

| Kode |
| --- |
| `ERR_BAD_OPTION_VALUE` |
| `ERR_BAD_OPTION` |
| `ECONNABORTED` |
| `ETIMEDOUT` |
| `ECONNREFUSED` |
| `ERR_NETWORK` |
| `ERR_FR_TOO_MANY_REDIRECTS` |
| `ERR_DEPRECATED` |
| `ERR_BAD_RESPONSE` |
| `ERR_BAD_REQUEST` |
| `ERR_CANCELED` |
| `ERR_NOT_SUPPORT` |
| `ERR_INVALID_URL` |
| `ERR_FORM_DATA_DEPTH_EXCEEDED` |

Konvensi library: semua kegagalan asal axios dilempar sebagai `AxiosError` (bukan `Error` mentah), dan error pihak ketiga dibungkus dengan `AxiosError.from(error, code, config, request, response)`. Stack error yang dibungkus ditambahkan di bawah `Caused by:`.

---

## TypeScript

Deklarasi resmi tersedia untuk ESM dan CJS:

- `index.d.ts` — ESM (`export type`/`export class`, `export default axios`)
- `index.d.cts` — CJS (`export = axios`)

```ts
import axios, {
  type AxiosRequestConfig,
  type AxiosResponse,
  AxiosError,
  AxiosHeaders,
  HttpStatusCode,
} from 'axios';

interface User {
  id: number;
  name: string;
}

const config: AxiosRequestConfig = { timeout: 3000 };
const res: AxiosResponse<User[]> = await axios.get<User[]>('/users', config);

if (res.status === HttpStatusCode.Ok) {
  console.log(res.data[0].name);
}
```

Tipe publik antara lain: `AxiosRequestConfig<D, P>`, `InternalAxiosRequestConfig`, `AxiosResponse`, `AxiosError<T, D, P>`, `CanceledError`, `AxiosHeaders`, `RawAxiosHeaders`, `RawAxiosRequestHeaders`, `RawAxiosResponseHeaders`, `AxiosAdapter`, `AxiosProgressEvent`, `Method`, `ResponseType`, `responseEncoding`, `TransitionalOptions`, `SerializerOptions`, `ParamsSerializerOptions<P>`, `CustomParamsSerializer<P>`, `HttpStatusCode`, `AxiosProxyConfig`, `AxiosBasicCredentials`, `AddressFamily`, `LookupAddress`.

Method yang didukung tipe `Method`: `GET`, `DELETE`, `HEAD`, `OPTIONS`, `POST`, `PUT`, `PATCH`, `PURGE`, `LINK`, `UNLINK`, `QUERY` (beserta varian lowercase).

`tsconfig.json` repositori: `module: node16`, `lib: ["dom", "es2015"]`, `strict: true`, `noEmit: true`.

---

## Arsitektur

```
lib/
├── adapters/      # I/O: xhr.js, http.js, fetch.js, adapters.js (capability selection)
├── cancel/        # CanceledError, CancelToken, isCancel
├── core/          # Domain logic: Axios, AxiosError, AxiosHeaders, InterceptorManager,
│                  # mergeConfig, dispatchRequest, settle, transformData, buildFullPath,
│                  # createMultipartBody, setFormDataHeaders, methodList,
│                  # assertParamsAcyclic, assertValidRequestUrl
├── defaults/      # index.js (defaults), transitional.js
├── helpers/       # Utilitas generik & reusable (buildURL, toFormData, composeSignals,
│                  # Http2Sessions, proxyFromEnv, speedometer, trackStream, validator, ...)
├── platform/      # node/ (default), browser/ (alias build), common/, index.js
├── axios.js       # Pembuatan instance default + ekspos properti statis
└── utils.js       # Helper tipe & proteksi prototype-pollution
```

Batas arsitektur (dari `AGENTS.md`):

- `lib/core/` = logika domain axios (dispatch, merge config, interceptor, header, error).
- `lib/adapters/` = satu-satunya tempat I/O; deteksi **kapabilitas**, bukan nama environment.
- `lib/platform/` = default Node; build browser mengandalkan alias package/rollup ke `lib/platform/browser`.
- `lib/helpers/` = tetap generik dan reusable; jangan menaruh logika request lifecycle spesifik axios di sini.
- File baru `lib/**/*.js`: ESM import dengan ekstensi `.js` eksplisit, `'use strict';` mengikuti file sekitarnya, dan gunakan `AxiosError`.
- Slot internal class memakai `Symbol` (mis. `$internals` di `AxiosHeaders`), bukan prefiks underscore.
- Gunakan `lib/helpers/bind.js`, bukan `Function.prototype.bind` langsung.

### Request lifecycle

1. User memanggil `axios()` atau method alias.
2. Merge defaults instance + config request via `mergeConfig`.
3. Request interceptor (LIFO default; FIFO bila `legacyInterceptorReqResOrdering: false`).
4. `transformRequest`.
5. Pemilihan adapter via `lib/adapters/adapters.js` (capability check).
6. Adapter melakukan HTTP request.
7. `transformResponse`.
8. Response interceptor (FIFO).
9. Resolve dengan `AxiosResponse` atau reject dengan `AxiosError`.

### Konvensi penamaan

- Class: `PascalCase` (`Axios`, `AxiosError`, `InterceptorManager`)
- Fungsi: `camelCase` (`buildURL`, `mergeConfig`, `dispatchRequest`)
- Kode error: `UPPER_SNAKE_CASE` sebagai konstanta di `AxiosError`

### Entry point & kondisi ekspor

| Kondisi | require | default (import) |
| --- | --- | --- |
| `types` | `./index.d.cts` | `./index.d.ts` |
| `bun` | `./dist/node/axios.cjs` | `./index.js` |
| `react-native` | `./dist/browser/axios.cjs` | `./dist/esm/axios.js` |
| `browser` | `./dist/browser/axios.cjs` | `./index.js` |
| `default` (Node) | `./dist/node/axios.cjs` | `./index.js` |

Subpath yang diekspor: `./lib/adapters/http.js`, `./lib/adapters/xhr.js`, `./package.json`, `./dist/browser/axios.cjs`, `./dist/node/axios.cjs`, serta jalur internal `./unsafe/*` (mis. `./unsafe/utils.js`, `./unsafe/core/settle.js`, `./unsafe/helpers/buildURL.js`).

Untuk browser/React Native, field `browser`/`react-native` memetakan `lib/adapters/http.js`, `lib/platform/node/*`, `classes/Buffer.js`, dan `classes/FormData.js` ke `lib/helpers/null.js` atau padanan browser.

---

## Skrip npm & Pengembangan

| Perintah | Fungsi |
| --- | --- |
| `npm run build` | `gulp clear && cross-env NODE_ENV=production rollup -c` — mengosongkan `dist/` lalu membuat bundle ESM/UMD/CJS browser & CJS Node. |
| `npm run lint` | `eslint lib/**/*.js` |
| `npm run fix` | `eslint --fix lib/**/*.js` |
| `npm test` | `npm run test:vitest` |
| `npm run test:vitest` | `vitest run` (semua project) |
| `npm run test:vitest:unit` | `vitest run --project unit` |
| `npm run test:vitest:browser` | `vitest run --project browser` |
| `npm run test:vitest:browser:headless` | `vitest run --project browser-headless` (parity CI) |
| `npm run test:vitest:watch` | `vitest` (watch mode) |
| `npm run test:smoke:cjs:vitest` | Smoke test CJS (mocha) pada paket ter-pack |
| `npm run test:smoke:esm:vitest` | Smoke test ESM (vitest) pada paket ter-pack |
| `npm run test:smoke:deno` | `deno task --cwd tests/smoke/deno test` |
| `npm run test:smoke:bun` | `bun test --cwd tests/smoke/bun` |
| `npm run test:module:cjs` | Uji tipe/kompatibilitas modul CJS |
| `npm run test:module:esm` | Uji tipe/kompatibilitas modul ESM |
| `npm start` | `node ./sandbox/server.js` (port 3000) |
| `npm run examples` | `node ./examples/server.js` (folder `examples/` tidak ada dalam struktur yang diberikan) |
| `npm run docs:dev` | `cd docs && npm run docs:dev` (folder `docs/` tidak disertakan dalam materi) |
| `npm run preversion` | `gulp version` (generate `lib/env/data.js` + update kontributor di `package.json`) |
| `npm run version` | `npm run build && git add package.json` |
| `npm run prepare` | `husky` |

Lint terfokus:

```bash
npx eslint lib/path/to/file.js
npm run test:vitest:unit -- tests/unit/path.test.js
```

Task Gulp yang tersedia (`gulpfile.js`): `clear`, `env`, `package`, `version`, `default`.
`lib/env/data.js` di-generate oleh `gulp version` — **jangan** diedit manual untuk pekerjaan fitur biasa. `dist/` juga dihasilkan Rollup dan tidak boleh diedit tangan.

---

## Pengujian

Layout test bersifat *runtime-first* (direktori `tests/` tidak disertakan penuh dalam materi, tetapi dirujuk oleh `AGENTS.md` dan skrip npm):

```
tests/unit/**/*.test.js
tests/browser/**/*.browser.test.js
tests/smoke/esm/**/*.smoke.test.js
tests/smoke/cjs/**/*.smoke.test.cjs
tests/smoke/deno/ , tests/smoke/bun/
tests/module/cjs/ (TypeScript 4.9) , tests/module/esm/ (TypeScript 5.x)
tests/setup/server.js
```

Ketentuan:

- Gunakan `tests/setup/server.js` untuk server HTTP lokal dan bersihkan dengan `try/finally`; server yang bocor menyebabkan Vitest hang.
- Test browser mengganti global (mis. XHR) — pulihkan global dan reset spy pada cleanup hook.
- Smoke/module suite menguji **paket hasil `npm pack`**, bukan source tree:

```bash
npm run build
npm pack
# install tarball ke tests/smoke/* atau tests/module/* yang relevan,
# lalu jalankan npm script suite tersebut
```

Urutan CI: install → lint → build → Playwright install → unit → browser headless → pack → module CJS/ESM & smoke → smoke Bun/Deno.

---

## Panduan Kontribusi

`AGENTS.md` adalah **panduan kontributor kanonik** untuk manusia maupun AI agent; `.github/copilot-instructions.md` hanya stub yang menunjuk ke sana. Dokumen terkait: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `COLLABORATOR_GUIDE.md`, `CONTRIBUTORS.md`, `SECURITY.md`, `THREATMODEL.md`, `MIGRATION_GUIDE.md`.

### Setup & keamanan

- Gunakan `npm ci` (repo `.npmrc` men-set `ignore-scripts=true`; CI memakai `npm ci --ignore-scripts`).
- Jangan menghapus `ignore-scripts=true`. Hooks: `npm rebuild husky && npx husky` sekali setelah fresh install.
- Penambahan/update dependensi bersifat security-sensitive; `package-lock.json` diperiksa `lockfile-lint` (host npm HTTPS + integrity hash).
- PR untuk package/lockfile/GitHub Actions hanya dari maintainer/bot; pertahankan delay Dependabot 7 hari kecuali kerentanan kritis.
- Jangan menambah runtime dependency baru tanpa diskusi — permukaan dependensi sengaja kecil.

### Pull request

- Wajib menambah/memperbarui entri di **`PRE_RELEASE_CHANGELOG.md`** untuk setiap PR (kategori: **Features**, **Bug Fixes**, **Documentation**, **Maintenance**). Pengecualian hanya untuk PR release-preparation otomatis yang berisi perubahan versi/metadata/lockfile/build saja.
- **`CHANGELOG.md` milik proses release** — jangan diperbarui pada PR fitur/fix.
- Jangan memperbarui `README.md` atau docs site untuk perubahan runtime/API yang belum dirilis; catat kebutuhan dokumentasi di **`PRE_RELEASE_DOCS.md`**.
- Beri label **`ai-assisted`** pada PR yang dibuat/diperbarui dengan bantuan AI:
  ```bash
  gh pr create --label ai-assisted
  gh pr edit <number-or-url> --add-label ai-assisted
  ```
  Jangan memakai emoji surfer sebagai penanda AI.
- Bug fix wajib punya regression test yang gagal sebelum fix dan lulus sesudahnya.
- Jalankan pemeriksaan lokal yang relevan: `npm run lint`, `npm run build`, `npm run test:vitest:unit`; perubahan adapter/browser juga `npm run test:vitest:browser:headless`; perubahan tipe publik memerlukan module test CJS/ESM yang sesuai.
- Jaga keselarasan runtime export, `index.d.ts`, dan `index.d.cts`.
- Gunakan **Conventional Commits** untuk judul dan commit (commitlint `@commitlint/config-conventional`, `header-max-length: 130`).
- `lint-staged` menjalankan `prettier --write` untuk `*.{js,cjs,mjs,ts,json,md,yml,yaml}`.
- Periksa diff akhir: tidak ada bundle generated, version churn, secret, debug code, focused test (`.only`, `fit`, `fdescribe`), atau suppress lint tanpa penjelasan.
- Nyatakan dampak semver dan perilaku breaking yang disengaja; lampirkan perintah yang benar-benar dijalankan beserta hasilnya.

### Kode sensitif keamanan

- Untuk pembacaan config yang memengaruhi perilaku, gunakan own-property check (`utils.hasOwnProp` / helper `own()`), bukan `in`, destructuring, atau `config.foo` langsung pada config tak dipercaya.
- Kode merge/materialisasi objek wajib terus memfilter `__proto__`, `constructor`, dan `prototype` — regresi di sini adalah bug keamanan.
- Perubahan pada konstruksi URL, redirect, proxy/env, XSRF, socket path, batas dekompresi, atau adapter harus merujuk `THREATMODEL.md` dan menambah regression test terfokus.
- `withXSRFToken` cross-origin harus eksplisit: hanya `true` yang memaksa pengiriman header XSRF lintas origin.
- Jangan melemahkan pengamanan `beforeRedirect`, proxy, atau `socketPath` tanpa test kebocoran kredensial/SSRF.

---

## Keamanan

Ringkasan `SECURITY.md`:

- Versi yang mendapat pembaruan keamanan: **0.x.x** dan **1.x.x**.
- **Jangan** melaporkan kerentanan melalui GitHub issue publik. Gunakan jalur privat: <https://github.com/axios/axios/security/advisories/new>.
- Komitmen resolusi & pengungkapan dalam **60 hari kalender** sejak laporan diterima; triase laporan out-of-scope ≤ 3 hari.
- Rilis npm dipublikasikan dari GitHub Actions dengan **npm provenance attestation** (default sejak **v1.6.1** untuk lini 1.x dan **v0.31.0** untuk lini 0.x; pengecualian: v0.28.0/v0.28.1 tetap berattestation, sedangkan v1.13.3 dan v0.29.0–v0.30.3 tanpa attestation).

Verifikasi provenance secara lokal:

```bash
npm audit signatures
```

Verifikasi sukses membuktikan tarball dibangun di lingkungan GitHub Actions `axios/axios` pada commit yang diketahui — bukan jaminan kode bebas bug. Detail attack surface, supply chain, dan runbook respons insiden ada di `THREATMODEL.md` (§2.6 non-goals, §3.7 incident response).

Mitra keamanan: [Socket Dev](https://socket.dev/), [GitHub Security Lab](https://securitylab.github.com/).

---

## Metadata Paket

| Field | Nilai |
| --- | --- |
| `name` | `axios` |
| `version` | `1.22.0` |
| `description` | Promise based HTTP client for the browser and node.js |
| `license` | MIT |
| `author` | Matt Zabriskie |
| `type` | `module` (source ESM) |
| `main` | `./dist/node/axios.cjs` |
| `module` | `./index.js` |
| `types` / `typings` | `index.d.ts` / `./index.d.ts` |
| `jsdelivr` / `unpkg` | `dist/axios.min.js` |
| `sideEffects` | `false` |
| `homepage` | <https://axios-http.com> |
| `repository` | `git+https://github.com/axios/axios.git` |
| `bugs` | <https://github.com/axios/axios/issues> |
| `keywords` | xhr, http, ajax, promise, node, browser, fetch, rest, api, client |

### Dependensi runtime

| Paket | Rentang |
| --- | --- |
| `follow-redirects` | `^1.16.2` |
| `form-data` | `^4.0.6` |
| `https-proxy-agent` | `^5.0.1` |

### devDependencies

`@babel/core ^7.29.7`, `@babel/preset-env ^7.29.7`, `@commitlint/cli ^21.2.4`, `@commitlint/config-conventional ^21.2.4`, `@eslint/js ^10.0.1`, `@rollup/plugin-alias ^6.0.1`, `@rollup/plugin-babel ^7.1.0`, `@rollup/plugin-commonjs ^29.0.3`, `@rollup/plugin-json ^6.1.0`, `@rollup/plugin-node-resolve ^16.0.3`, `@rollup/plugin-terser ^1.0.2`, `@vitest/browser ^5.0.5`, `@vitest/browser-playwright ^5.0.5`, `abortcontroller-polyfill ^1.7.8`, `acorn ^8.19.0`, `body-parser ^2.4.0`, `cross-env ^10.1.0`, `dev-null ^0.1.1`, `eslint ^10.13.0`, `express ^5.3.0`, `formdata-node ^6.0.3`, `formidable ^3.5.4`, `fs-extra ^11.4.1`, `get-stream ^9.0.1`, `globals ^17.13.0`, `gulp ^5.0.1`, `husky ^9.1.7`, `lint-staged ^17.6.0`, `minimist ^1.2.8`, `multer ^2.5.0`, `playwright ^1.64.1`, `prettier ^3.9.10`, `rollup ^4.66.0`, `rollup-plugin-bundle-size ^1.0.3`, `selfsigned ^5.5.0`, `stream-throttle ^0.1.3`, `typescript ^7.0.2`, `vitest ^5.0.5`.

### Isi paket yang dipublikasikan (`files`)

```
index.js, index.d.ts, index.d.cts, CHANGELOG.md, MIGRATION_GUIDE.md, lib/,
dist/axios.js, dist/axios.min.js, dist/axios.min.js.map,
dist/esm/axios.js, dist/esm/axios.min.js, dist/esm/axios.min.js.map,
dist/browser/axios.cjs, dist/node/axios.cjs
```

### Berkas konfigurasi di root

`eslint.config.js`, `rollup.config.js`, `webpack.config.js`, `vitest.config.js`, `gulpfile.js`, `tsconfig.json`, `tslint.json` (extends `dtslint/dtslint.json`), `.husky/commit-msg`, `.devcontainer/devcontainer.json`.

---

## Ekosistem

Daftar lengkap ada di `ECOSYSTEM.md`. Beberapa contoh:

**Umum**
- [axios-cache-plugin](https://github.com/jin5354/axios-cache-plugin) — cache request GET
- [axios-extensions](https://github.com/kuitos/axios-extensions) — throttling & cache GET
- [@3846masa/axios-cookiejar-support](https://github.com/3846masa/axios-cookiejar-support) — dukungan tough-cookie
- [axios-vcr](https://github.com/nettofarah/axios-vcr) — rekam & putar ulang request
- [r2curl](https://github.com/uyu423/r2curl) — ekstrak perintah cURL dari objek axios
- [axios-url-template](https://github.com/rafw87/axios-url-template) — dukungan URL template

**API client**
- [@hey-api/openapi-ts](https://heyapi.dev/openapi-ts/clients/axios), [zodios](https://www.zodios.org), [@hyper-fetch/axios](https://hyperfetch.bettertyped.com/docs/integrations/adapter-axios/overview/), [swagger-taxos-codegen](https://github.com/michalzaq12/swagger-taxos-codegen)

**Logging & debugging**
- [axios-debug-log](https://github.com/Gerhut/axios-debug-log), [axios-response-logger](https://github.com/srph/axios-response-logger), [axios-curlirize](https://www.npmjs.com/package/axios-curlirize)

**React & Redux**
- [axios-hooks](https://github.com/simoneb/axios-hooks), [react-hooks-axios](https://github.com/use-hooks/react-hooks-axios), [redux-axios-middleware](https://github.com/svrcekmichal/redux-axios-middleware), [redux-saga-requests](https://github.com/klis87/redux-saga-requests), [@react-cmpt/react-request-hook](https://github.com/react-cmpt/react-request-hook)

**Unit testing**
- [axios-mock-adapter](https://github.com/ctimmerm/axios-mock-adapter), [moxios](https://github.com/axios/moxios), [axiosist](https://github.com/Gerhut/axiosist), [axios-test-instance](https://github.com/remcohaszing/axios-test-instance), [mocha-axios](https://github.com/jdrydn/mocha-axios)

---

## Penulis & Kontributor

**Author:** Matt Zabriskie

Kontributor yang tercatat pada `package.json`:

- Jay ([@jasonsaayman](https://github.com/jasonsaayman))
- Matt Zabriskie ([@mzabriskie](https://github.com/mzabriskie))
- Dmitriy Mozgovoy ([@DigitalBrainJS](https://github.com/DigitalBrainJS))
- Nick Uraltsev ([@nickuraltsev](https://github.com/nickuraltsev))
- Emily Morehouse ([@emilyemorehouse](https://github.com/emilyemorehouse))
- Rubén Norte ([@rubennorte](https://github.com/rubennorte))
- Justin Beckwith ([@JustinBeckwith](https://github.com/JustinBeckwith))
- Martti Laine ([@codeclown](https://github.com/codeclown))
- Xianming Zhong ([@chinesedfan](https://github.com/chinesedfan))
- Shaan Majid ([@shaanmajid](https://github.com/shaanmajid))
- Remco Haszing ([@remcohaszing](https://github.com/remcohaszing))
- Willian Agostini ([@WillianAgostini](https://github.com/WillianAgostini))
- Rikki Gibson ([@RikkiGibson](https://github.com/RikkiGibson))

> Daftar ini juga diperbarui otomatis oleh task `gulp package`, yang mengambil kontributor dengan minimal 3 kontribusi dari GitHub API. Daftar lengkap: `CONTRIBUTORS.md`. Alamat email penulis/kontak langsung **tidak dapat dipastikan dari kode sumber**.

---

## Badges

Tidak ada definisi badge yang disertakan dalam materi sumber (badge README hanya disebut secara umum di `CHANGELOG.md`). Badge berikut disusun **dari metadata `package.json`** (nama paket dan lisensi), bukan disalin dari README asli:

```markdown
[![npm version](https://img.shields.io/npm/v/axios.svg)](https://www.npmjs.com/package/axios)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
```

---

## Lisensi

**MIT** — Copyright (c) 2014-present Matt Zabriskie & Collaborators.

Teks lengkap tersedia di berkas [`LICENSE`](LICENSE).