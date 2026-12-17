# validator.js

**String validation and sanitization**

`validator.js` adalah pustaka open-source untuk validasi dan sanitasi string. Pustaka ini menyediakan kumpulan fungsi yang komprehensif untuk memvalidasi dan membersihkan string untuk berbagai format, termasuk email, URL, alamat IP, kartu kredit, IBAN, dan banyak lagi, dengan dukungan locale yang sangat luas.

## Metadata Paket

- **Nama**: `validator`
- **Versi**: `13.15.35`
- **Lisensi**: MIT
- **Repository**: [https://github.com/validatorjs/validator.js](https://github.com/validatorjs/validator.js)
- **Homepage**: [https://github.com/validatorjs/validator.js](https://github.com/validatorjs/validator.js)

## Prasyarat

- **Node.js**: `>= 0.10`
- **Runtime Dependencies**: Tidak ada (zero runtime dependencies).

## Instalasi

Menggunakan npm:
```sh
npm install validator
```

Untuk penggunaan di browser, Anda dapat menggunakan file build yang telah di-generate (`validator.js` atau `validator.min.js`) yang tersedia di dalam paket npm atau melalui Bower (`validator-js`).

## Cara Penggunaan

### Node.js / ES Modules

```javascript
import validator from 'validator';

validator.isEmail('foo@bar.com'); //=> true
validator.isURL('https://example.com'); //=> true
validator.isMobilePhone('any', 'en-US'); //=> false
```

### CommonJS

```javascript
const validator = require('validator');

validator.isEmail('foo@bar.com'); //=> true
```

### Perintah CLI (Pengembangan)

- `npm run build`: Membangun distribusi Node, ES module, dan browser.
- `npm test`: Menjalankan build, lint, dan suite tes Mocha.
- `npm run lint`: Memeriksa `src/` dan `test/` menggunakan ESLint.
- `npm run lint:fix`: Memperbaiki masalah ESLint secara otomatis.

## Fitur Utama

### Validators
Fungsi untuk memvalidasi format string. Beberapa di antaranya:
- **Identitas & Kontak**: `isEmail`, `isMobilePhone`, `isPassportNumber`, `isIdentityCard`, `isTaxID`
- **Jaringan & Web**: `isURL`, `isIP`, `isIPRange`, `isFQDN`, `isMACAddress`, `isPort`, `isMailtoURI`
- **Keuangan & Pembayaran**: `isCreditCard`, `isIBAN`, `isBIC`, `isBtcAddress`, `isEthereumAddress`, `isCurrency`, `isVAT`, `isLuhnNumber`
- **Format & Standar**: `isUUID`, `isULID`, `isISBN`, `isISSN`, `isISIN`, `isEAN`, `isIMEI`, `isISO8601`, `isRFC3339`, `isISO31661Alpha2`, `isISO31661Alpha3`, `isISO31661Numeric`, `isISO4217`, `isISO6346`, `isFreightContainerID`, `isISO6391`, `isISO15924`
- **String & Karakter**: `isAlpha`, `isAlphanumeric`, `isNumeric`, `isInt`, `isFloat`, `isDecimal`, `isHexadecimal`, `isOctal`, `isBase32`, `isBase58`, `isBase64`, `isJSON`, `isJWT`, `isMD5`, `isHash`, `isHexColor`, `isRgbColor`, `isHSL`, `isAscii`, `isMultibyte`, `isFullWidth`, `isHalfWidth`, `isVariableWidth`
- **Tanggal & Waktu**: `isDate`, `isTime`, `isAfter`, `isBefore`
- **Lainnya**: `isBoolean`, `isLocale`, `isSemVer`, `isSlug`, `isLicensePlate`, `isStrongPassword`, `isPostalCode`, `isLatLong`, `isMimeType`, `isDataURI`, `isMagnetURI`, `isAbaRouting`

*(Catatan: Banyak validator mendukung opsi `locale` untuk validasi spesifik wilayah/negara).*

### Sanitizers, Normalizers & Converters
Fungsi untuk membersihkan, menormalisasi, atau mengonversi string:
- **Konversi**: `toDate`, `toFloat`, `toInt`, `toBoolean`
- **Trim & Whitespace**: `trim`, `ltrim`, `rtrim`, `stripLow`
- **Escape & Unescape**: `escape`, `unescape`
- **Filter Karakter**: `whitelist`, `blacklist`, `isWhitelisted`
- **Normalisasi**: `normalizeEmail`

### Dukungan Locale
Banyak validator dan sanitizers mendukung berbagai locale (misalnya `en-US`, `id-ID`, `de-DE`, dll.) yang diekspor sebagai daftar, seperti:
- `isAlphaLocales`
- `isAlphanumericLocales`
- `isMobilePhoneLocales`
- `isPostalCodeLocales`
- `passportNumberLocales`
- `ibanLocales`
- `isFloatLocales`

## Arsitektur Proyek

Struktur folder utama dari repositori ini:
```text
├── src
│   ├── index.js         # Mendefinisikan ekspor publik
│   └── lib
│       ├── util         # Utilitas bersama (helpers)
│       ├── isEmail.js   # Implementasi validator/sanitizer individu
│       └── ...          # Modul lainnya
├── test                 # Berisi tes API (misal: validators.test.js)
├── build-browser.mjs    # Skrip untuk membangun bundle browser (Rollup)
├── package.json         # Metadata paket dan skrip build
├── AGENTS.md            # Panduan untuk agen AI / kontributor teknis
├── CONTRIBUTING.md      # Panduan kontribusi
├── SECURITY.md          # Kebijakan keamanan
└── THREAT_MODEL.md      # Model ancaman keamanan
```

**Catatan Build**:
- File seperti `index.js`, `lib/`, `es/`, `validator.js`, dan `validator.min.js` adalah file yang di-generate secara otomatis oleh Babel dan Rollup. File-file ini **tidak boleh** diedit atau di-commit secara manual.
- Build browser dibuat menggunakan `build-browser.mjs` dengan Rollup dan Babel.

## Panduan Kontribusi

Kontribusi sangat diterima! Proyek ini mengikuti alur kerja Git "fork-and-pull".
1. Fork repositori di GitHub.
2. Clone proyek ke mesin lokal Anda.
3. Install dependensi pengembangan:
   ```sh
   npm install --legacy-peer-deps
   ```
4. Lakukan perubahan Anda (fokus pada folder `src/` dan `test/`).
5. Jalankan tes untuk memastikan tidak ada yang rusak:
   ```sh
   npm test
   ```
6. Commit dan push perubahan Anda ke fork Anda, lalu ajukan Pull Request.

Untuk detail lebih lanjut, silakan baca `CONTRIBUTING.md`.

## Metadata & Dependensi Pengembangan

Proyek ini tidak memiliki dependensi runtime. Dependensi pengembangan (`devDependencies`) digunakan untuk build, lint, dan tes:
- **Build & Transpile**: `@babel/cli`, `@babel/core`, `@babel/preset-env`, `@babel/register`, `@rollup/plugin-babel`, `rollup`
- **Linting**: `eslint`, `eslint-config-airbnb-base`, `eslint-plugin-import`, `babel-eslint`
- **Testing**: `mocha`, `nyc`, `timezone-mock`
- **Utilities**: `npm-run-all`, `rimraf`, `uglify-js`, `babel-plugin-add-module-exports`

## Kontak & Penulis

- **Author**: Chris O'Hara <cohara87@gmail.com>
- **Contributors**: Anthony Nandaa ([@profnandaa](https://github.com/profnandaa))
- **Issues / Bug Tracker**: [https://github.com/validatorjs/validator.js/issues](https://github.com/validatorjs/validator.js/issues)

## Lisensi

[MIT](LICENSE)

Copyright (c) 2018 Chris O'Hara <cohara87@gmail.com>

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.