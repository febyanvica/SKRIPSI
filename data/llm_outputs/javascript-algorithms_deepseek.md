# javascript-algorithms

Repositori ini berisi kumpulan algoritma dan struktur data yang diimplementasikan dalam JavaScript. Proyek ini ditujukan untuk keperluan pembelajaran, latihan, dan persiapan wawancara teknis (interview preparation).

Berdasarkan `package.json`, nama paket adalah `javascript-algorithms-and-data-structures` dengan versi `0.0.4` dan deskripsi "Algorithms and data-structures implemented on JavaScript".

## Daftar Isi

- [Deskripsi Proyek](#deskripsi-proyek)
- [Fitur Utama](#fitur-utama)
- [Arsitektur](#arsitektur)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Metadata Paket](#metadata-paket)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak / Penulis](#kontak--penulis)

## Deskripsi Proyek

`javascript-algorithms` adalah repositori open source yang menyediakan implementasi berbagai algoritma dan struktur data dalam bahasa JavaScript. Berdasarkan struktur folder dan kode sumber, repositori ini mencakup topik-topik seperti kriptografi, graf, pemrosesan gambar, linked list, matematika, machine learning, pencarian, himpunan (sets), pengurutan (sorting), stack, statistik, string, dan tree.

Repositori juga menyertakan direktori `playground` untuk bereksperimen dengan kode algoritma, serta direktori `utils` yang berisi utilitas seperti `Comparator`.

## Fitur Utama

Berdasarkan struktur folder `src/`, repositori ini menyediakan:

**Algoritma (`src/algorithms/`):**
- `cryptography`
- `graph`
- `image-processing`
- `linked-list`
- `math`
- `ml` (machine learning)
- `search`
- `sets`
- `sorting`
- `stack`
- `statistics`
- `string`
- `tree`
- `uncategorized`

**Struktur Data (`src/data-structures/`):**
- `bloom-filter`
- `deque`
- `disjoint-set`
- `doubly-linked-list`
- `graph`
- `hash-table`
- `heap`
- `linked-list`
- `lru-cache`
- `priority-queue`
- `queue`
- `stack`
- `tree`
- `trie`

**Utilitas (`src/utils/`):**
- `comparator`

**Playground (`src/playground/`):**
- `playground.js` — tempat menulis kode eksperimen
- `__test__/playground.test.js` — pengujian playground

Contoh implementasi yang terlihat pada kode sumber antara lain: `kNN`, `KMeans`, `prim`, `kruskal`, `dijkstra`, `graphBridges`, `rabinKarp`, `HeapSort`, `MergeSort`, `QuickSort`, `RadixSort`, `ShellSort`, `AvlTree`, `Trie`, `LRUCache`, `HashTable`, `LinkedList`, `Queue`, `Stack`, `Deque`, `Graph`, serta berbagai fungsi bitwise dan matematika (mis. `factorial`, `fibonacci`, `fibonacciNth`, `squareRoot`, `liuHui`, `degreeToRadian`, `radianToDegree`).

## Arsitektur

Struktur folder repositori (berdasarkan materi yang diberikan):

```
├── .husky
│   └── pre-commit
├── assets
├── src
│   ├── algorithms
│   │   ├── cryptography
│   │   ├── graph
│   │   ├── image-processing
│   │   ├── linked-list
│   │   ├── math
│   │   ├── ml
│   │   ├── search
│   │   ├── sets
│   │   ├── sorting
│   │   ├── stack
│   │   ├── statistics
│   │   ├── string
│   │   ├── tree
│   │   └── uncategorized
│   ├── data-structures
│   │   ├── bloom-filter
│   │   ├── deque
│   │   ├── disjoint-set
│   │   ├── doubly-linked-list
│   │   ├── graph
│   │   ├── hash-table
│   │   ├── heap
│   │   ├── linked-list
│   │   ├── lru-cache
│   │   ├── priority-queue
│   │   ├── queue
│   │   ├── stack
│   │   ├── tree
│   │   └── trie
│   ├── playground
│   │   ├── __test__
│   │   └── playground.js
│   └── utils
│       └── comparator
├── BACKERS.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── jest.config.js
├── LICENSE
├── package-lock.json
└── package.json
```

Direktori `src/algorithms` berisi implementasi algoritma yang dikelompokkan berdasarkan kategori, sedangkan `src/data-structures` berisi implementasi struktur data. Direktori `src/utils/comparator` menyediakan utilitas pembanding yang digunakan bersama oleh berbagai modul (mis. oleh `Sort`, `Heap`, dan `LinkedList`).

## Prasyarat

Berdasarkan field `engines` pada `package.json`:

- Node.js `>=22.0.0`
- npm `>=10.0.0`

## Instalasi

Repositori ini menggunakan npm sebagai manajer paket (terdapat `package-lock.json`).

```bash
npm install
```

Script `prepare` yang terdefinisi akan menjalankan `husky` (persiapan git hooks).

## Cara Penggunaan

### Menjalankan pengujian

```bash
npm test
```

Berdasarkan `jest.config.js`, Jest digunakan sebagai test runner dengan pola `testRegex: '(/__tests__/.*|(\\.|/)(test|spec))\\.jsx?$'` dan `testPathIgnorePatterns` untuk `node_modules`.

### Menjalankan linting

```bash
npm run lint
```

Perintah ini menjalankan `eslint ./src/**`.

### Cakupan pengujian (coverage)

```bash
npm run coverage
```

Perintah ini menjalankan `npm run test -- --coverage`.

### CI

```bash
npm run ci
```

Menjalankan `npm run lint && npm run coverage`.

### Menjalankan playground

Berdasarkan komentar pada `src/playground/playground.js`, pengujian playground dapat dijalankan dengan:

```bash
npm test -- 'playground'
```

Di dalam `playground.js` disediakan fungsi `playground()` yang dapat diisi kode eksperimen. Contoh pada kode sumber mengimpor `factorial` dan mengembalikan `factorial(5)`.

### Contoh penggunaan modul

Contoh berdasarkan kode sumber:

```js
import factorial from '../algorithms/math/factorial/factorial';

factorial(5); // 120
```

```js
import kNN from './kNN';

kNN([[1, 1], [2, 2]], [1, 2], [1, 1]); // 1
```

```js
import Graph from './Graph';
import GraphVertex from './GraphVertex';
import GraphEdge from './GraphEdge';
import prim from './prim';

const a = new GraphVertex('A');
const b = new GraphVertex('B');
const edge = new GraphEdge(a, b, 2);
const graph = new Graph().addEdge(edge);
const mst = prim(graph);
```

> Catatan: jalur impor di atas disederhanakan; sesuaikan dengan lokasi file sebenarnya.

## Metadata Paket

Berdasarkan `package.json`:

| Field | Nilai |
|---|---|
| name | `javascript-algorithms-and-data-structures` |
| version | `0.0.4` |
| description | Algorithms and data-structures implemented on JavaScript |
| author | Oleksii Trekhleb (https://trekhleb.dev) |
| license | MIT |
| main | `index.js` |
| homepage | https://github.com/trekhleb/javascript-algorithms#readme |
| repository | git+https://github.com/trekhleb/javascript-algorithms.git |
| bugs | https://github.com/trekhleb/javascript-algorithms/issues |

**Keywords:** `computer-science`, `cs`, `algorithms`, `data-structures`, `javascript`, `algorithm`, `javascript-algorithms`, `sorting-algorithms`, `graph`, `tree`, `interview`, `interview-preparation`.

**Scripts:**

| Script | Perintah |
|---|---|
| `lint` | `eslint ./src/**` |
| `test` | `jest` |
| `coverage` | `npm run test -- --coverage` |
| `ci` | `npm run lint && npm run coverage` |
| `prepare` | `husky` |

**devDependencies:**

| Paket | Versi |
|---|---|
| `@babel/cli` | `^7.28.6` |
| `@babel/preset-env` | `^7.29.0` |
| `@types/jest` | `^30.0.0` |
| `eslint` | `^8.57.1` |
| `eslint-config-airbnb` | `^19.0.4` |
| `eslint-plugin-import` | `^2.32.0` |
| `eslint-plugin-jest` | `^27.9.0` |
| `eslint-plugin-jsx-a11y` | `^6.10.2` |
| `husky` | `^9.1.7` |
| `jest` | `^30.2.0` |
| `pngjs` | `^7.0.0` |

Berdasarkan `jest.config.js`, konfigurasi coverage threshold global adalah: statements 100, branches 95, functions 100, lines 100. Direktori output coverage adalah `./coverage/`.

Berdasarkan `.husky/pre-commit`, hook pre-commit menjalankan `npm run lint`.

## Panduan Kontribusi

Berdasarkan `CONTRIBUTING.md`:

**Aturan Umum**

- Sebisa mungkin ikuti format markdown dan kode yang sudah ada.
- Jangan lupa menjalankan `npm run lint` dan `npm test` sebelum mengirim pull request.
- Pastikan **100%** kode Anda tercakup oleh tes.

**Kontribusi Terjemahan Baru**

- Buat file `README.xx-XX.md` baru berisi terjemahan di samping file `README.md` utama, di mana `xx-XX` adalah kode locale dan negara/wilayah. Contoh: `en-US`, `zh-CN`, `zh-TW`, `ko-KR`, dan sebagainya.
- Anda juga dapat menerjemahkan semua sub-folder lain dengan membuat file `README.xx-XX.md` terkait di masing-masing folder.

**Kontribusi Algoritma Baru**

- Buat pull request yang **spesifik** dan **fokus**. Alih-alih menyumbangkan "beberapa algoritma sorting" sekaligus, sumbangkan satu per satu secara terpisah (mis. satu pull request untuk "Quick Sort", satu lagi untuk "Heap Sort", dan seterusnya).
- Sediakan **README.md** untuk setiap algoritma **beserta penjelasan** algoritma dan **tautan** untuk bacaan lebih lanjut.
- Deskripsikan apa yang Anda lakukan dalam kode menggunakan **komentar**.

Proyek ini juga memiliki `CODE_OF_CONDUCT.md` (Contributor Covenant Code of Conduct, versi 1.4).

## Lisensi

Berdasarkan file `LICENSE` dan metadata `package.json`, proyek ini dilisensikan di bawah **MIT License**.

```
The MIT License (MIT)

Copyright (c) 2018 Oleksii Trekhleb
```

## Kontak / Penulis

- **Author:** Oleksii Trekhleb (https://trekhleb.dev)
- **Repository:** https://github.com/trekhleb/javascript-algorithms
- **Issues:** https://github.com/trekhleb/javascript-algorithms/issues
- **Homepage:** https://github.com/trekhleb/javascript-algorithms#readme

Berdasarkan `BACKERS.md`, dukungan untuk proyek dapat diberikan melalui GitHub Sponsors (https://github.com/sponsors/trekhleb) atau Patreon (https://www.patreon.com/trekhleb).