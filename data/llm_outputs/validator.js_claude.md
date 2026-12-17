# validator.js

![Lisensi: MIT](https://img.shields.io/badge/lisensi-MIT-blue.svg)
![Versi: 13.15.35](https://img.shields.io/badge/versi-13.15.35-green.svg)
![Node: >= 0.10](https://img.shields.io/badge/node-%3E%3D%200.10-brightgreen.svg)
![Dependensi runtime: tidak ada](https://img.shields.io/badge/dependensi%20runtime-0-success.svg)

Pustaka JavaScript untuk **validasi dan sanitasi string** (paket NPM: `validator`).

Seluruh fungsi diekspor lewat satu objek `validator` (`src/index.js`). Fungsi-fungsinya bekerja pada string sebagai argumen utama, dan paket ini tidak memiliki dependensi runtime.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Daftar Fungsi](#daftar-fungsi)
- [Arsitektur dan Struktur Proyek](#arsitektur-dan-struktur-proyek)
- [Pengembangan](#pengembangan)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Keamanan](#keamanan)
- [Metadata Paket](#metadata-paket)
- [Riwayat Perubahan](#riwayat-perubahan)
- [Lisensi](#lisensi)
- [Penulis dan Kontak](#penulis-dan-kontak)

## Fitur Utama

- **Validator string** dalam jumlah besar, mulai dari email, URL, alamat IP, tanggal dan waktu, UUID, hingga hash, JWT, dan JSON.
- **Validator data finansial dan identitas**: nomor kartu kredit, IBAN, BIC, nomor routing ABA, EAN, ISBN, ISSN, ISIN, alamat BTC dan Ethereum, ID pajak, nomor paspor, kartu identitas, VAT, dan lainnya.
- **Dukungan locale** untuk sebagian validator (misalnya `isAlpha`, `isAlphanumeric`, `isMobilePhone`, `isPostalCode`, `isPassportNumber`, `isFloat`, `isIBAN`). Daftar locale yang didukung diekspor sebagai properti, misalnya `isAlphaLocales` dan `isMobilePhoneLocales`.
- **Sanitizer dan normalizer**: `trim`, `ltrim`, `rtrim`, `escape`, `unescape`, `stripLow`, `whitelist`, `blacklist`, `normalizeEmail`.
- **Konverter**: `toDate`, `toFloat`, `toInt`, `toBoolean`.
- **Opsi per fungsi**, digabungkan dengan nilai default (contohnya `isURL`, `isEmail`, `isDate`, `isFQDN`, `isJSON`).
- **Tiga bentuk distribusi** yang dihasilkan dari `src/`: modul Node.js, modul ES, dan bundel browser (UMD, juga versi minified).
- **Tanpa dependensi runtime**. Paket di `devDependencies` hanya dipakai untuk build, lint, dan pengujian.

## Prasyarat

- **Node.js**: `package.json` mendeklarasikan `"node": ">= 0.10"` pada `engines`. Untuk pengembangan lokal, `AGENTS.md` menyarankan rilis Node.js LTS terbaru.
- **npm**, yang menjadi jalur resmi untuk build dan pengujian.

## Instalasi

```sh
npm install validator
```

Untuk mengembangkan proyek ini (dari salinan repositori):

```sh
npm install --legacy-peer-deps
```

Perintah `--legacy-peer-deps` mengikuti `AGENTS.md`, yang menyebutnya sebagai cara instalasi yang didokumentasikan di `CONTRIBUTING.md` dan dipakai CI. `CONTRIBUTING.md` sendiri hanya menulis `npm install`.

Proyek ini juga memiliki `bower.json` (nama paket Bower: `validator-js`, berkas utama: `validator.js`).

## Cara Penggunaan

Semua fungsi tersedia sebagai properti dari objek `validator`.

```js
import validator from 'validator';

validator.isEmail('foo@bar.com');          // validasi email
validator.isInt('123');                    // true
validator.isPort('8080');                  // true (0-65535, tanpa nol di depan)
validator.isIP('192.168.0.1', { version: 4 }); // true
validator.isUUID('00000000-0000-0000-0000-000000000000'); // true (nil UUID)
validator.isLength('abc', { min: 1, max: 5 }); // true
validator.isJSON('{"a":1}');               // true
validator.isSlug('hello-world');           // true
validator.isTime('13:45');                 // true
validator.isIn('a', ['a', 'b']);           // true
validator.contains('hello world', 'world'); // true
```

Sanitizer dan konverter:

```js
validator.trim('  abc  ');                 // 'abc'
validator.escape('<a href="x">');          // '&lt;a href=&quot;x&quot;&gt;'
validator.unescape('&lt;b&gt;');           // '<b>'
validator.toInt('42');                     // 42
validator.toFloat('3.14');                 // 3.14 (NaN jika bukan float yang valid)
```

Fungsi yang menerima opsi menggabungkannya dengan nilai default:

```js
validator.isURL('https://example.com/path', {
  protocols: ['http', 'https'],
  require_protocol: true,
});

validator.isEmpty('   ', { ignore_whitespace: true });

validator.isBase64('Zm9v', { urlSafe: false });
```

Fungsi dengan locale melempar `Error` bila locale tidak dikenal (contohnya `isAlpha`, yang default-nya `en-US`):

```js
validator.isAlpha('abc');                  // locale default: 'en-US'
validator.isAlpha('abc', 'en-US', { ignore: '-' });
validator.isAlphaLocales;                  // daftar locale yang didukung
```

> **Catatan**: argumen utama fungsi validator adalah string. Fungsi seperti `isAlpha`, `isInt`, dan `isURL` memanggil `assertString` pada argumen tersebut. Perilaku untuk tipe lain ditentukan oleh dokumentasi API masing-masing fungsi (lihat `THREAT_MODEL.md`).

### Penggunaan di browser

Proses build menghasilkan `validator.js` (format UMD, dengan nama global `validator`, mengikuti `name` di `package.json`) dan `validator.min.js`.

```html
<script src="validator.min.js"></script>
<script>
  validator.isInt('123');
</script>
```

> Contoh di atas hanya menggambarkan bentuk pemakaian. Jalur berkas yang sebenarnya bergantung pada cara Anda menyajikan hasil build.

### Opsi penting yang terlihat di kode sumber

| Fungsi | Opsi (nilai default bila ada) |
| --- | --- |
| `isURL` | `protocols` (`['http','https','ftp']`), `require_tld` (`true`), `require_protocol` (`false`), `require_host` (`true`), `require_port` (`false`), `require_valid_protocol` (`true`), `allow_underscores` (`false`), `allow_trailing_dot` (`false`), `allow_protocol_relative_urls` (`false`), `allow_fragments` (`true`), `allow_query_components` (`true`), `validate_length` (`true`), `max_allowed_length` (`2084`), serta `host_whitelist`, `host_blacklist`, `disallow_auth` |
| `isEmail` | `allow_display_name` (`false`), `allow_underscores` (`false`), `require_display_name` (`false`), `allow_utf8_local_part` (`true`), `require_tld` (`true`), `blacklisted_chars` (`''`), `ignore_max_length` (`false`), `host_blacklist` (`[]`), `host_whitelist` (`[]`) |
| `isFQDN` | `require_tld` (`true`), `allow_underscores` (`false`), `allow_trailing_dot` (`false`), `allow_numeric_tld` (`false`), `allow_wildcard` (`false`), `ignore_max_length` (`false`) |
| `isDate` | `format` (`'YYYY/MM/DD'`), `delimiters` (`['/', '-']`), `strictMode` (`false`); string sebagai argumen kedua diperlakukan sebagai `format` (kompatibilitas mundur) |
| `isTime` | `hourFormat` (`'hour24'` atau `'hour12'`), `mode` (`'default'`, `'withSeconds'`, `'withOptionalSeconds'`) |
| `isJSON` | `allow_primitives` (`false`), `allow_any_value` (`false`) |
| `isInt` | `allow_leading_zeroes`, `min`, `max`, `lt`, `gt` |
| `isFloat` | `locale`, `min`, `max`, `lt`, `gt` |
| `isLength` | `min`, `max`, `discreteLengths`; bentuk lama `isLength(str, min [, max])` tetap didukung |
| `isIP` | `version` (`4` atau `6`); bentuk lama `isIP(str [, version])` tetap didukung |
| `isBase64` | `urlSafe` (`false`), `padding` (default `!urlSafe`) |
| `isBase32` | `crockford` (`false`) |
| `isEmpty` | `ignore_whitespace` (`false`) |
| `contains` | `ignoreCase` (`false`), `minOccurrences` (`1`) |
| `isAlpha` | argumen kedua `locale` (default `'en-US'`), argumen ketiga berisi opsi `ignore` (string atau `RegExp`) |
| `isAfter` / `isBefore` | `comparisonDate`; bentuk lama (tanggal sebagai argumen kedua) tetap didukung |
| `isUUID` | argumen kedua `version`: `1`-`8`, `'nil'`, `'max'`, `'loose'`, atau `'all'` (default) |
| `isHash` | argumen kedua `algorithm`: `md5`, `md4`, `sha1`, `sha256`, `sha384`, `sha512`, `ripemd128`, `ripemd160`, `tiger128`, `tiger160`, `tiger192`, `crc32`, `crc32b` |

Opsi untuk fungsi lain tidak seluruhnya dapat dipastikan dari materi yang tersedia.

## Daftar Fungsi

Daftar berikut diambil dari ekspor di `src/index.js`.

**Konversi**: `toDate`, `toFloat`, `toInt`, `toBoolean`, `toString`

**Perbandingan dan pola**: `equals`, `contains`, `matches`, `isIn`

**Jaringan dan internet**: `isEmail`, `isURL`, `isMACAddress`, `isIP`, `isIPRange`, `isFQDN`, `isPort`, `isDataURI`, `isMagnetURI`, `isMailtoURI`, `isMimeType`, `isLatLong`

**Tanggal dan waktu**: `isDate`, `isTime`, `isAfter`, `isBefore`, `isISO8601`, `isRFC3339`

**Teks dan karakter**: `isAlpha`, `isAlphanumeric`, `isNumeric`, `isLowercase`, `isUppercase`, `isAscii`, `isFullWidth`, `isHalfWidth`, `isVariableWidth`, `isMultibyte`, `isSurrogatePair`, `isEmpty`, `isLength`, `isByteLength`, `isSlug`, `isLocale`, `isStrongPassword`

**Angka**: `isInt`, `isFloat`, `isDecimal`, `isHexadecimal`, `isOctal`, `isDivisibleBy`

**Warna**: `isHexColor`, `isRgbColor`, `isHSL`

**Identifier dan hash**: `isUUID`, `isULID`, `isMongoId`, `isMD5`, `isHash`, `isJWT`, `isJSON`, `isSemVer`

**Encoding**: `isBase32`, `isBase58`, `isBase64`

**Finansial, bank, dan kripto**: `isCreditCard`, `isLuhnNumber`, `isIBAN`, `isBIC`, `isAbaRouting`, `isCurrency`, `isBtcAddress`, `isEthereumAddress`

**Identitas, dokumen, dan kode produk**: `isIdentityCard`, `isPassportNumber`, `isTaxID`, `isVAT`, `isMobilePhone`, `isPostalCode`, `isLicensePlate`, `isIMEI`, `isEAN`, `isISBN`, `isISSN`, `isISIN`, `isISRC`

**Standar ISO**: `isISO6346` (beserta `isFreightContainerID`), `isISO6391`, `isISO15924`, `isISO31661Alpha2`, `isISO31661Alpha3`, `isISO31661Numeric`, `isISO4217`

**Sanitasi dan normalisasi**: `trim`, `ltrim`, `rtrim`, `escape`, `unescape`, `stripLow`, `whitelist`, `blacklist`, `isWhitelisted`, `normalizeEmail`

**Properti lain**: `version`, serta daftar locale `isAlphaLocales`, `isAlphanumericLocales`, `passportNumberLocales`, `isFloatLocales`, `isMobilePhoneLocales`, `isPostalCodeLocales`, `ibanLocales`

## Arsitektur dan Struktur Proyek

```
.
├── src
│   ├── index.js          # titik masuk: mengimpor semua fungsi dan mengekspor objek `validator`
│   └── lib
│       ├── util          # helper bersama (mis. assertString, merge, toString, checkHost)
│       ├── alpha.js      # tabel regex locale untuk alpha/alphanumeric dan pemisah desimal
│       ├── isXxx.js      # satu berkas per validator
│       └── ...           # sanitizer, konverter, dan normalizer (trim, escape, toInt, ...)
├── AGENTS.md             # panduan untuk agen pengodean AI
├── bower.json
├── build-browser.mjs     # skrip pembuat bundel browser (Rollup + Babel)
├── CHANGELOG.md
├── CONTRIBUTING.md
├── jsconfig.json
├── LICENSE
├── package.json
├── SECURITY.md
└── THREAT_MODEL.md
```

Pola umum yang terlihat di kode sumber:

- Setiap validator atau sanitizer berada di satu berkas `src/lib/<nama>.js` dengan ekspor default, lalu didaftarkan di `src/index.js`.
- Argumen string biasanya diperiksa dengan helper `assertString`, dan opsi digabungkan dengan nilai default melalui helper `merge`.
- Data statis (tabel locale, kode negara, format) disimpan di berkas sumber, misalnya `alpha.js`, `isIBAN.js`, dan `isTaxID.js`.

### Berkas hasil build

Berkas berikut **dihasilkan** dari `src/` dan tidak boleh diedit atau di-commit secara manual (`AGENTS.md`, `CONTRIBUTING.md`):

| Hasil | Dibuat oleh |
| --- | --- |
| `index.js` dan `lib/` (distribusi Node.js) | `npm run build:node` (`babel src -d .`) |
| `es/` (distribusi modul ES) | `npm run build:es` (`babel src -d es --env-name=es`) |
| `validator.js` (bundel browser UMD) | `npm run build:browser` (`node build-browser.mjs`, Rollup + Babel; target `node 0.10` dan `ie 11`) |
| `validator.min.js` | skrip `minify` (`uglifyjs`) |

Berkas yang diterbitkan ke npm dibatasi oleh kolom `files` di `package.json`: `index.js`, `es`, `lib`, `README.md`, `LICENSE`, `validator.js`, `validator.min.js`. Paket ditandai `"sideEffects": false`.

## Pengembangan

Skrip yang tersedia di `package.json`:

| Perintah | Fungsi |
| --- | --- |
| `npm run build` | Menjalankan seluruh `build:*` secara paralel (Node, ES, browser) |
| `npm run lint` | ESLint pada `src` dan `test` |
| `npm run lint:fix` | ESLint dengan `--fix` |
| `npm run clean` | Menghapus hasil build (`clean:node`, `clean:es`, `clean:browser`) |
| `npm test` | Menjalankan `test:ci` (didahului `pretest`: build lalu lint) |

Pengujian memakai Mocha, Babel, dan nyc (`test:ci`). Keluaran cakupan di `coverage/` dan `.nyc_output/` dihasilkan otomatis dan tidak perlu di-commit.

Untuk menjalankan satu pengujian saja, `AGENTS.md` menyarankan:

```sh
npm test -- --grep '<nama pengujian>'
```

Sebelum menganggap perubahan selesai, jalankan `npm test` secara penuh.

> Folder `test/` dirujuk oleh `package.json` dan `AGENTS.md`, tetapi tidak tercantum pada struktur folder yang diberikan sehingga isinya tidak dapat dipastikan dari materi ini.

## Panduan Kontribusi

Proyek ini memakai alur kerja Git **fork-and-pull** (`CONTRIBUTING.md`):

1. Fork repositori di GitHub.
2. Clone proyek ke mesin lokal.
3. Kerjakan di fork Anda:
   - Instal proyek dengan `npm install`.
   - Fokuskan perubahan pada folder `src/`, `test/`, dan/atau `README.md`.
   - Jangan mengubah `validator.js`, `validator.min.js`, dan berkas di `lib/` secara manual karena dibuat otomatis saat menjalankan `npm test`.
   - Ubah atau tambah pengujian bila perlu, jalankan pengujian, dan pastikan lulus.
   - Perbarui `README.md` bila diperlukan.
4. Commit perubahan ke branch Anda sendiri.
5. Gabungkan perubahan terbaru dari "upstream" dan selesaikan konflik bila ada.
6. Push ke fork Anda.
7. Kirim Pull Request.

Panduan tambahan dari `AGENTS.md`:

- Perubahan normal menargetkan branch `master`.
- Jaga perubahan tetap fokus pada perilaku yang dilaporkan. Hindari perubahan API, format, berkas hasil build, atau tabel data yang tidak terkait.
- Perbaikan bug sebaiknya disertai uji regresi yang gagal sebelum perbaikan dan lulus sesudahnya.
- Pisahkan perubahan data locale/format statis dari perubahan algoritma bila memungkinkan.
- Perbarui `README.md` bila API publik, opsi, kontrak nilai kembalian, atau batasan yang terdokumentasi berubah.

### Kontribusi finansial

Kontribusi finansial diterima melalui [Open Collective](https://opencollective.com/validatorjs), baik sebagai [backer](https://opencollective.com/validatorjs#backer) maupun [sponsor](https://opencollective.com/validatorjs#sponsor).

## Keamanan

- **Versi yang didukung**: bila ada masalah keamanan yang terkonfirmasi, hanya versi terbaru yang dijamin akan ditambal (`SECURITY.md`).
- **Pelaporan kerentanan**: jangan mengungkapkan masalah keamanan secara publik. Laporkan ke Node.js Security Working Group melalui [program HackerOne](https://hackerone.com/nodejs-ecosystem) untuk modul ekosistem npm, atau ke [Snyk Security Team](https://snyk.io/vulnerability-disclosure).
- **Model ancaman**: `THREAT_MODEL.md` memuat panduan non-mengikat tentang batas keamanan, properti yang diharapkan, dan skenario ancaman. Beberapa poin yang perlu diketahui pengguna:
  - validator.js tidak melakukan operasi jaringan, berkas, basis data, atau pembuatan proses saat dipakai secara normal, dan tidak menyimpan state antar-permintaan.
  - Hasil `true` dari sebuah validator **bukan** jaminan bahwa nilai aman untuk setiap konteks pemakaian atau keluaran, dan bukan pengganti autentikasi, otorisasi, maupun encoding sesuai konteks (HTML, SQL, shell, dan sebagainya).
  - Pustaka ini tidak memverifikasi bahwa email, nomor telepon, instrumen pembayaran, alamat kripto, atau identifier lain benar-benar ada atau dimiliki seseorang.
  - Untuk `RegExp` yang Anda berikan sendiri (misalnya ke `matches`), perilaku sumber dayanya menjadi tanggung jawab pemanggil.
  - Aplikasi sebaiknya tetap menerapkan batas ukuran input dan sumber daya pada tingkat aplikasi.

## Metadata Paket

| Kolom | Nilai |
| --- | --- |
| Nama | `validator` |
| Deskripsi | String validation and sanitization |
| Versi | `13.15.35` |
| Berkas utama (`main`) | `index.js` |
| Lisensi | MIT |
| Engine Node.js | `>= 0.10` |
| Beranda | https://github.com/validatorjs/validator.js |
| Repositori | `git+https://github.com/validatorjs/validator.js.git` |
| Pelacak isu | https://github.com/validatorjs/validator.js/issues |
| Kata kunci | validator, validation, validate, sanitization, sanitize, sanitisation, sanitise, assert |

**Dependensi runtime**: tidak ada.

**Dependensi pengembangan** (`devDependencies`):

| Paket | Versi |
| --- | --- |
| `@babel/cli` | `^7.28.3` |
| `@babel/core` | `^7.28.5` |
| `@babel/preset-env` | `^7.28.5` |
| `@babel/register` | `^7.28.3` |
| `@rollup/plugin-babel` | `^6.1.0` |
| `babel-eslint` | `^10.0.1` |
| `babel-plugin-add-module-exports` | `^1.0.0` |
| `eslint` | `^4.19.1` |
| `eslint-config-airbnb-base` | `^12.1.0` |
| `eslint-plugin-import` | `^2.11.0` |
| `mocha` | `^6.2.3` |
| `npm-run-all` | `^4.1.5` |
| `nyc` | `^14.1.0` |
| `rimraf` | `^3.0.0` |
| `rollup` | `^4.53.2` |
| `timezone-mock` | `^1.3.6` |
| `uglify-js` | `^3.0.19` |

## Riwayat Perubahan

Lihat [CHANGELOG.md](CHANGELOG.md). Entri terbaru di berkas tersebut adalah versi `13.15.35`, antara lain: dukungan Kosovo (`XK` / `XXK`) pada `isISO31661Alpha2`/`isISO31661Alpha3`, perbaikan locale `pt-BR` pada `isTaxID`, locale `fr-DJ` pada `isMobilePhone`, locale `MC` pada `isPostalCode`, dan pembatasan karakter pada `isSlug`.

## Lisensi

Dirilis di bawah lisensi **MIT**. Hak cipta (c) 2018 Chris O'Hara. Teks lengkap ada di berkas [LICENSE](LICENSE).

## Penulis dan Kontak

- **Penulis**: Chris O'Hara <cohara87@gmail.com>
- **Kontributor** (tercatat di `package.json`): Anthony Nandaa (https://github.com/profnandaa)
- **Isu dan bug**: https://github.com/validatorjs/validator.js/issues
- Daftar kontributor lain dapat dilihat di [halaman kontributor GitHub](https://github.com/validatorjs/validator.js/graphs/contributors).