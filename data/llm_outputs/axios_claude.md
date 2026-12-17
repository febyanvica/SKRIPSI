# axios

> Promise based HTTP client for the browser and node.js

[![npm](https://img.shields.io/npm/v/axios)](https://www.npmjs.com/package/axios)
[![license](https://img.shields.io/npm/l/axios)](LICENSE)
[![types](https://img.shields.io/npm/types/axios)](index.d.ts)

**axios** adalah klien HTTP berbasis Promise untuk browser dan Node.js. Instans default diekspor dari `lib/axios.js` melalui `index.js`. Build untuk browser memakai adapter XHR atau Fetch, sedangkan Node.js memakai adapter HTTP/HTTPS. Pemilihan platform berada di `lib/platform/`.

- Versi paket: `1.22.0` (menurut `package.json`)
- Situs: <https://axios-http.com>
- Repositori: <https://github.com/axios/axios>

---

## Daftar Isi

1. [Fitur Utama](#fitur-utama)
2. [Prasyarat](#prasyarat)
3. [Instalasi](#instalasi)
4. [Cara Penggunaan](#cara-penggunaan)
5. [Arsitektur](#arsitektur)
6. [Metadata Paket](#metadata-paket)
7. [Pengembangan dan Panduan Kontribusi](#pengembangan-dan-panduan-kontribusi)
8. [Keamanan](#keamanan)
9. [Ekosistem](#ekosistem)
10. [Lisensi](#lisensi)
11. [Penulis dan Kontak](#penulis-dan-kontak)

---

## Fitur Utama

Daftar berikut hanya memuat kemampuan yang terlihat dalam kode sumber, deklarasi tipe, dan changelog yang disediakan.

- **API berbasis Promise** untuk browser dan Node.js, dengan satu instans default dan kemampuan membuat instans baru (`axios.create`).
- **Beberapa adapter**: nilai default `adapter` adalah `['xhr', 'http', 'fetch']`. Adapter dipilih berdasarkan kapabilitas lewat `lib/adapters/adapters.js`, dan tersedia melalui `axios.getAdapter`.
- **Alias metode HTTP**: `request`, `get`, `delete`, `head`, `options`, `post`, `put`, `patch`, `postForm`, `putForm`, `patchForm`, dan `query` (lihat `index.d.ts`).
- **Interceptor** untuk request dan response (`InterceptorManager`). Interceptor request mendukung `synchronous` dan `runWhen`.
- **Transformasi data** otomatis lewat `transformRequest` dan `transformResponse`: serialisasi JSON, `URLSearchParams`, `FormData`, dan multipart.
- **Penanganan form data**: `axios.toFormData` dan `axios.formToJSON`.
- **Pembatalan request** dengan `CancelToken` (legacy) maupun `AbortSignal`, serta `isCancel` dan `CanceledError`.
- **Error terstandar** lewat `AxiosError` dengan kode seperti `ERR_NETWORK`, `ECONNABORTED`, `ETIMEDOUT`, `ERR_BAD_RESPONSE`, `ERR_BAD_REQUEST`, `ERR_CANCELED`, dan `ERR_INVALID_URL`. Pengecekan lewat `axios.isAxiosError`.
- **`AxiosHeaders`**: normalisasi header tanpa membedakan huruf besar/kecil, termasuk `parseParameters()` untuk parsing parameter header.
- **Pengaturan default**: `timeout: 0`, `xsrfCookieName: 'XSRF-TOKEN'`, `xsrfHeaderName: 'X-XSRF-TOKEN'`, `maxContentLength: -1`, `maxBodyLength: -1`, dan `validateStatus` yang menerima status 200–299.
- **Opsi transitional**: `silentJSONParsing`, `forcedJSONParsing`, `clarifyTimeoutError`, `legacyInterceptorReqResOrdering`, `advertiseZstdAcceptEncoding`, `validateStatusUndefinedResolves`, dan `encodeBasicAuthUsername`.
- **Progress event** unggah/unduh (`AxiosProgressEvent`) dan batas laju (`maxUploadRate`/`maxDownloadRate` pada tipe).
- **Enum `HttpStatusCode`** untuk kode status HTTP.
- **Pengukuran durasi respons**: `response.duration` (milidetik), ditambahkan pada v1.21.0 menurut changelog.
- **Dukungan TypeScript**: `index.d.ts` untuk ESM dan `index.d.cts` untuk CommonJS (`export = axios`).
- **Dukungan proxy** (`AxiosProxyConfig`, penanganan `NO_PROXY` menurut changelog) dan dependensi `https-proxy-agent`.

---

## Prasyarat

| Komponen | Keterangan |
| --- | --- |
| Node.js / versi runtime minimum | Tidak dapat dipastikan dari kode sumber. Field `engines` tidak terlihat dalam potongan `package.json` yang diberikan. |
| Package manager | `npm` (repositori memakai `package-lock.json` dan `npm ci`). |
| Runtime yang dirujuk skrip uji | Node.js, browser (lewat Playwright), Bun, dan Deno (`test:smoke:bun`, `test:smoke:deno`). |
| Browser | Build browser tersedia, tetapi daftar versi browser yang didukung tidak dapat dipastikan dari kode sumber. |

---

## Instalasi

Perintah `npm install axios` mengikuti nama paket `axios` di registri NPM (ekosistem yang disebutkan pada konteks repositori).

```bash
npm install axios
```

Bundle untuk CDN juga dirujuk pada metadata paket (`jsdelivr` dan `unpkg` menunjuk ke `dist/axios.min.js`).

> Perintah instalasi lain (yarn, pnpm, bower) dan URL CDN lengkap dengan versi tidak dapat dipastikan dari kode sumber yang diberikan.

---

## Cara Penggunaan

### ESM

`index.js` mengekspor instans default sekaligus *named export* (`Axios`, `AxiosError`, `CanceledError`, `isCancel`, `CancelToken`, `VERSION`, `all`, `Cancel`, `isAxiosError`, `spread`, `toFormData`, `AxiosHeaders`, `HttpStatusCode`, `formToJSON`, `getAdapter`, `mergeConfig`, `create`).

```js
import axios from 'axios';

const response = await axios.get('https://example.com/api', {
  params: { page: 1 },
});

console.log(response.status);
console.log(response.data);
```

### Metode alias

```js
await axios.post('https://example.com/api', { nama: 'contoh' });
await axios.put('https://example.com/api/1', { nama: 'baru' });
await axios.delete('https://example.com/api/1');
```

### Membuat instans

```js
import axios from 'axios';

const client = axios.create({
  baseURL: 'https://example.com',
  timeout: 5000,
});

const { data } = await client.get('/users');
```

### Interceptor

```js
axios.interceptors.request.use((config) => {
  // ubah konfigurasi sebelum request dikirim
  return config;
});

axios.interceptors.response.use((response) => {
  // proses respons
  return response;
});
```

Urutan eksekusi (menurut `AGENTS.md`):

- Interceptor request berjalan **terakhir-didaftarkan-pertama** (LIFO) secara default. Dengan `transitional.legacyInterceptorReqResOrdering: false`, urutan menjadi **pertama-didaftarkan-pertama** (FIFO).
- Interceptor response berjalan **pertama-didaftarkan-pertama** (FIFO).

### Penanganan error

```js
import axios, { isAxiosError } from 'axios';

try {
  await axios.get('https://example.com/api');
} catch (err) {
  if (isAxiosError(err)) {
    console.log(err.code, err.response?.status);
  }
}
```

### Pembatalan request

```js
const controller = new AbortController();

axios.get('https://example.com/api', { signal: controller.signal });

controller.abort();
```

`CancelToken` (legacy) juga masih didukung berdampingan dengan `AbortSignal`.

### Skrip npm yang tersedia

| Perintah | Fungsi |
| --- | --- |
| `npm run build` | `gulp clear` lalu build produksi dengan Rollup |
| `npm test` | Menjalankan `vitest run` |
| `npm run test:vitest:unit` | Uji unit |
| `npm run test:vitest:browser` | Uji browser |
| `npm run test:vitest:browser:headless` | Uji browser headless |
| `npm run lint` | `eslint lib/**/*.js` |
| `npm run fix` | `eslint --fix lib/**/*.js` |
| `npm start` | Menjalankan server sandbox (`node ./sandbox/server.js`) |

Server sandbox mendengarkan di `localhost:3000`, menyajikan `client.html` pada `/`, dan menyediakan endpoint `/api` yang mengembalikan URL, metode, header, dan body JSON dari request. Berkas `dist/axios.js` perlu dibangun terlebih dahulu agar `/axios.js` dapat disajikan.

> Dokumentasi lengkap seluruh opsi `AxiosRequestConfig` dan skema `AxiosResponse` tidak dapat dipastikan dari materi yang diberikan karena `index.d.ts` terpotong. Lihat situs resmi <https://axios-http.com>.

---

## Arsitektur

```text
axios
├── index.js / index.d.ts / index.d.cts   # Entry point publik (ESM, tipe ESM, tipe CJS)
├── lib/
│   ├── axios.js            # Membuat instans default dan mengekspos API publik
│   ├── utils.js            # Helper generik non-spesifik axios
│   ├── core/               # Logika domain: Axios, AxiosError, AxiosHeaders,
│   │                       # InterceptorManager, mergeConfig, dispatchRequest, settle, dll.
│   ├── adapters/           # Lapisan I/O: xhr.js, http.js, fetch.js, adapters.js
│   ├── cancel/             # CancelToken, CanceledError, isCancel
│   ├── defaults/           # Konfigurasi default dan opsi transitional
│   ├── helpers/            # Utilitas reusable: buildURL, toFormData, parseHeaders, dll.
│   └── platform/           # Pemilihan platform: node/, browser/, common/
├── sandbox/                # Server dan klien untuk percobaan manual
├── scripts/                # Skrip bantu build dan benchmark
├── gulpfile.js             # Task: clear, env, package, version
├── rollup.config.js        # Konfigurasi bundling
├── vitest.config.js        # Konfigurasi pengujian
└── eslint.config.js        # Konfigurasi lint
```

### Batas arsitektur (menurut `AGENTS.md`)

- `lib/core/`: logika domain axios (dispatch request, merge config, interceptor, header, error).
- `lib/adapters/`: melakukan I/O. Preferensi adapter default `['xhr', 'http', 'fetch']`; pemilihan berdasarkan kapabilitas, bukan nama environment.
- `lib/platform/`: memilih Node secara default. Build browser memakai aliasing paket/Rollup ke `lib/platform/browser`.
- `lib/helpers/`: harus tetap generik dan dapat dipakai di luar axios.

### Siklus hidup request

1. Pengguna memanggil `axios()` atau alias metode.
2. Konfigurasi default instans digabung dengan konfigurasi request lewat `mergeConfig`.
3. Interceptor request dijalankan.
4. Fungsi `transformRequest` diterapkan.
5. Adapter dipilih lewat pengecekan kapabilitas di `lib/adapters/adapters.js`.
6. Adapter melakukan request HTTP.
7. Fungsi `transformResponse` diterapkan.
8. Interceptor response dijalankan.
9. Promise di-*resolve* dengan `AxiosResponse` atau di-*reject* dengan `AxiosError`.

### Peta ekspor paket

| Lingkungan | Entry |
| --- | --- |
| Node (`require`) | `./dist/node/axios.cjs` |
| Node (`import`) | `./index.js` |
| Browser (`require`) | `./dist/browser/axios.cjs` |
| Browser (`import`) | `./index.js` |
| React Native | `./dist/browser/axios.cjs` (require) / `./dist/esm/axios.js` (default) |
| Bun | `./dist/node/axios.cjs` (require) / `./index.js` (default) |
| Tipe | `./index.d.cts` (require) / `./index.d.ts` (default) |

Pada build browser dan React Native, `lib/adapters/http.js` dan modul platform Node diganti dengan `lib/helpers/null.js` atau `lib/platform/browser/index.js` melalui field `browser`/`react-native` di `package.json`.

---

## Metadata Paket

| Field | Nilai |
| --- | --- |
| Nama | `axios` |
| Versi | `1.22.0` |
| Deskripsi | Promise based HTTP client for the browser and node.js |
| Tipe modul | `module` (ESM) |
| Lisensi | MIT |
| Homepage | <https://axios-http.com> |
| Repositori | <https://github.com/axios/axios.git> |
| Issue tracker | <https://github.com/axios/axios/issues> |
| `sideEffects` | `false` |
| Kata kunci | xhr, http, ajax, promise, node, browser, fetch, rest, api, client |

### Dependensi runtime

| Paket | Versi |
| --- | --- |
| `follow-redirects` | `^1.16.2` |
| `form-data` | `^4.0.6` |
| `https-proxy-agent` | `^5.0.1` |

### Dependensi pengembangan (ringkasan)

Build dan lint: `rollup` (`^4.66.0`) beserta plugin `@rollup/*`, `@babel/core`, `@babel/preset-env`, `gulp`, `eslint`, `prettier`, `typescript`.
Uji: `vitest`, `@vitest/browser`, `@vitest/browser-playwright`, `playwright`.
Server uji/sandbox: `express`, `body-parser`, `multer`, `formidable`.
Alur kerja commit: `husky`, `lint-staged`, `@commitlint/cli`, `@commitlint/config-conventional`.

Daftar lengkap beserta versinya ada di `package.json`.

---

## Pengembangan dan Panduan Kontribusi

Ringkasan berikut diambil dari `AGENTS.md`, panduan kontributor kanonis untuk manusia maupun agen AI. Baca juga `CONTRIBUTING.md`, `SECURITY.md`, dan `THREATMODEL.md` (disebut di `AGENTS.md`).

### Setup

```bash
npm ci
```

- Repositori memakai `.npmrc` dengan `ignore-scripts=true`; CI memakai `npm ci --ignore-scripts`. Jangan hapus pengaturan ini.
- Jika git hooks dibutuhkan setelah instalasi baru: `npm rebuild husky && npx husky` sekali.
- Penambahan/pembaruan dependensi bersifat sensitif keamanan. PR paket, lockfile, dan GitHub Actions hanya untuk maintainer/bot.
- Jangan menambahkan dependensi runtime baru tanpa diskusi.

### Perintah umum

```bash
npm run build                      # build artefak publikasi
npm run lint                       # lint sumber
npm run test:vitest:unit           # uji unit
npx playwright install             # sebelum menjalankan uji browser
npm run test:vitest:browser:headless
```

Urutan CI: install → lint → build → install Playwright → unit → browser headless → pack → uji modul CJS/ESM dan smoke → smoke Bun/Deno.

### Aturan kontribusi

- Gunakan **Conventional Commits** untuk judul PR dan commit (divalidasi `commitlint`, panjang header maksimum 130 karakter).
- Setiap PR **wajib** menambah/memperbarui entri di `PRE_RELEASE_CHANGELOG.md` (kecuali PR persiapan rilis otomatis). `CHANGELOG.md` hanya diperbarui saat persiapan rilis.
- Perubahan dokumentasi untuk API yang belum dirilis dicatat di `PRE_RELEASE_DOCS.md`, bukan langsung di `README.md`.
- Perbaikan bug memerlukan uji regresi.
- Jaga agar ekspor runtime, `index.d.ts`, dan `index.d.cts` tetap sinkron.
- Jangan mengedit `dist/` secara manual (dihasilkan oleh Rollup).
- Gunakan `AxiosError` (bukan `Error` mentah) untuk kegagalan yang berasal dari axios.
- Gunakan label `ai-assisted` pada PR yang dibuat atau diperbarui dengan bantuan AI.
- Gaya kode: kelas PascalCase, fungsi camelCase, kode error UPPER_SNAKE_CASE, impor ESM dengan ekstensi `.js` eksplisit.

---

## Keamanan

Menurut `SECURITY.md`:

- Versi yang menerima pembaruan keamanan: `0.x.x` dan `1.x.x`.
- Laporkan kerentanan **secara privat** melalui *security advisory* GitHub (<https://github.com/axios/axios/security>), bukan melalui issue publik.
- Komitmen penyelesaian dan pengungkapan setiap advisory yang valid dalam 60 hari kalender sejak laporan awal.
- Tarball npm dipublikasikan dari GitHub Actions dengan *npm provenance attestation*. Verifikasi lokal dengan `npm audit signatures`.
- Detail permukaan serangan dan model ancaman ada di `THREATMODEL.md`.

---

## Ekosistem

`ECOSYSTEM.md` memuat daftar pustaka terkait axios yang dikelola komunitas, antara lain:

- **Umum**: `axios-vcr`, `axios-extensions`, `axios-cache-plugin`, `axios-fetch`, `r2curl`
- **Klien API**: `@hey-api/openapi-ts`, `@hyper-fetch/axios`, `swagger-taxos-codegen`, `zodios`
- **Logging dan debugging**: `axios-response-logger`, `axios-debug-log`, `axios-curlirize`
- **React dan Redux**: `axios-hooks`, `react-hooks-axios`, `redux-saga-requests`, `redux-axios-middleware`
- **Unit testing**: `axiosist`, `axios-mock-adapter`, `axios-test-instance`, `moxios`, `mocha-axios`

Untuk menambahkan entri, buka pull request.

---

## Lisensi

Proyek ini dilisensikan di bawah **MIT** (field `license` di `package.json`).

```text
Copyright (c) 2014-present Matt Zabriskie & Collaborators
```

Teks lengkap lisensi tersedia di berkas [LICENSE](LICENSE).

---

## Penulis dan Kontak

- **Penulis**: Matt Zabriskie
- **Kontributor** (menurut `package.json`): Jay ([jasonsaayman](https://github.com/jasonsaayman)), Matt Zabriskie ([mzabriskie](https://github.com/mzabriskie)), Dmitriy Mozgovoy ([DigitalBrainJS](https://github.com/DigitalBrainJS)), Nick Uraltsev ([nickuraltsev](https://github.com/nickuraltsev)), Emily Morehouse ([emilyemorehouse](https://github.com/emilyemorehouse)), Rubén Norte ([rubennorte](https://github.com/rubennorte)), Justin Beckwith ([JustinBeckwith](https://github.com/JustinBeckwith)), Martti Laine ([codeclown](https://github.com/codeclown)), Xianming Zhong ([chinesedfan](https://github.com/chinesedfan)), Shaan Majid ([shaanmajid](https://github.com/shaanmajid)), Remco Haszing ([remcohaszing](https://github.com/remcohaszing)), Willian Agostini ([WillianAgostini](https://github.com/WillianAgostini)), Rikki Gibson ([RikkiGibson](https://github.com/RikkiGibson))
- **Issue / bug report**: <https://github.com/axios/axios/issues>
- **Laporan keamanan**: <https://github.com/axios/axios/security>
- **Alamat email kontak**: Tidak dapat dipastikan dari kode sumber.