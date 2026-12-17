# javascript-algorithms

Algoritma dan struktur data yang diimplementasikan dengan JavaScript.

Repositori ini (nama paket NPM: `javascript-algorithms-and-data-structures`, versi `0.0.4`) berisi kumpulan implementasi algoritma dan struktur data dalam JavaScript, lengkap dengan pengujian unit menggunakan Jest. Kata kunci paket mencakup `computer-science`, `algorithms`, `data-structures`, `sorting-algorithms`, `graph`, `tree`, `interview`, dan `interview-preparation`.

## Daftar Isi

- [Persyaratan](#persyaratan)
- [Instalasi](#instalasi)
- [Skrip yang Tersedia](#skrip-yang-tersedia)
- [Struktur Proyek](#struktur-proyek)
- [Isi Repositori](#isi-repositori)
  - [Struktur Data](#struktur-data)
  - [Algoritma](#algoritma)
  - [Utilitas](#utilitas)
- [Contoh Penggunaan](#contoh-penggunaan)
- [Playground](#playground)
- [Pengujian](#pengujian)
- [Kontribusi](#kontribusi)
- [Kode Etik](#kode-etik)
- [Pendukung Proyek](#pendukung-proyek)
- [Lisensi](#lisensi)

## Persyaratan

Sesuai field `engines` pada `package.json`:

- Node.js `>=22.0.0`
- npm `>=10.0.0`

## Instalasi

Klona repositori, lalu pasang dependensi:

```bash
git clone https://github.com/trekhleb/javascript-algorithms.git
cd javascript-algorithms
npm install
```

Skrip `prepare` menjalankan `husky`, yang memasang Git hook pada folder `.husky`.

## Skrip yang Tersedia

| Perintah | Fungsi |
| --- | --- |
| `npm run lint` | Menjalankan ESLint pada `./src/**` |
| `npm test` | Menjalankan seluruh pengujian dengan Jest |
| `npm run coverage` | Menjalankan pengujian dengan laporan cakupan (coverage) |
| `npm run ci` | Menjalankan `lint`, lalu `coverage` |

Git hook `pre-commit` (di `.husky/pre-commit`) menjalankan `npm run lint` sebelum setiap commit.

## Struktur Proyek

```text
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

## Isi Repositori

Seluruh kode berada di dalam `src/` dan ditulis sebagai modul ES (`import` / `export`).

### Struktur Data

Folder `src/data-structures` berisi:

| Folder | Keterangan |
| --- | --- |
| `bloom-filter` | Bloom filter |
| `deque` | `Deque`, antrean dua sisi berbasis `DoublyLinkedList` |
| `disjoint-set` | `DisjointSet` (dipakai oleh algoritma Kruskal) |
| `doubly-linked-list` | `DoublyLinkedList` |
| `graph` | `Graph`, `GraphVertex`, `GraphEdge` |
| `hash-table` | `HashTable` berbasis `LinkedList` |
| `heap` | `Heap`, `MinHeap`, `MaxHeap`, serta varian `MinHeapAdhoc` dan `MaxHeapAdhoc` |
| `linked-list` | `LinkedList` |
| `lru-cache` | `LRUCache` (HashMap + doubly linked list) dan `LRUCacheOnMap` |
| `priority-queue` | `PriorityQueue` |
| `queue` | `Queue` berbasis `LinkedList` |
| `stack` | `Stack` berbasis `LinkedList` |
| `tree` | `BinaryTreeNode`, `BinarySearchTree`, `AvlTree` (turunan `BinarySearchTree`) |
| `trie` | `Trie` dan `TrieNode` |

Metode publik yang terlihat pada kode sumber, misalnya:

- **`LinkedList`**: `prepend`, `append`, `insert`, `delete`, `find`, `deleteHead`, `deleteTail`, `fromArray`, `toArray`, `toString`, `reverse`
- **`Stack`**: `isEmpty`, `peek`, `push`, `pop`, `toArray`, `toString`
- **`Queue`**: `isEmpty`, `peek`, `enqueue`, `dequeue`, `toString`
- **`Deque`**: `isEmpty`, `peekFront`, `peekBack`, `addFront`, `addBack`, `removeFront`, `removeBack`, `size`, `toArray`, `toString`
- **`HashTable`**: `hash`, `set`, `get`, `has`, `delete`, `getKeys`, `getValues`
- **`Heap`**: `peek`, `poll`, `add`, `remove`, `find`, `isEmpty`, `toString`
- **`Trie`**: `addWord`, `deleteWord`, `suggestNextCharacters`, `doesWordExist`, `getLastCharacterNode`
- **`Graph`**: `addVertex`, `getVertexByKey`, `getNeighbors`, `getAllVertices`, `getAllEdges`, `addEdge`, `deleteEdge`, `findEdge`, `getWeight`, `reverse`, `getVerticesIndices`, `getAdjacencyMatrix`, `toString`
- **`LRUCache`**: `get`, `set` (konstruktor menerima `capacity`)
- **`AvlTree`**: `insert`, `remove`, `balance`, dan metode rotasi (`rotateLeftLeft`, `rotateLeftRight`, `rotateRightLeft`, `rotateRightRight`)

### Algoritma

Folder `src/algorithms` dibagi menjadi kategori berikut: `cryptography`, `graph`, `image-processing`, `linked-list`, `math`, `ml`, `search`, `sets`, `sorting`, `stack`, `statistics`, `string`, `tree`, dan `uncategorized`.

Implementasi yang terlihat pada kode sumber yang tersedia:

| Kategori | Implementasi |
| --- | --- |
| `graph` | `prim` (pohon rentang minimum; melempar error untuk graf berarah), `kruskal`, `dijkstra`, `graphBridges` |
| `math` | `factorial`, `fibonacci`, `fibonacciNth`, `squareRoot`, `liuHui`, `degreeToRadian`, `radianToDegree`, operasi matriks (`Matrix.js`) |
| `math/bits` | `getBit`, `setBit`, `clearBit`, `updateBit`, `isEven`, `isPositive`, `isPowerOfTwo`, `bitLength`, `bitsDiff`, `countSetBits`, `fullAdder`, `multiply`, `multiplyUnsigned`, `multiplyByTwo`, `divideByTwo`, `switchSign` |
| `ml` | `kNN` (k-nearest neighbors), `kMeans` |
| `sets` | `btPowerSet`, `bwPowerSet`, `caPowerSet` (power set) |
| `sorting` | `HeapSort`, `MergeSort`, `QuickSort`, `RadixSort`, `ShellSort` (semuanya turunan kelas dasar `Sort`) |
| `string` | `rabinKarp` (menggunakan `PolynomialHash`) |

Fungsi operasi matriks yang diekspor oleh `Matrix.js`: `shape`, `validateSameShape`, `generate`, `zeros`, `dot`, `t`, `walk`, `getCellAtIndex`, `updateCellAtIndex`, `add`, `mul`, `sub`.

> Daftar di atas hanya mencakup berkas yang tersedia pada materi sumber. Folder lain pada struktur proyek (misalnya `cryptography`, `search`, `statistics`, `tree`) mungkin memiliki implementasi tambahan yang tidak dapat dipastikan dari materi ini.

### Utilitas

- **`Comparator`** (`src/utils/comparator`): pembungkus fungsi pembanding. Menyediakan `equal`, `lessThan`, `greaterThan`, `lessThanOrEqual`, `greaterThanOrEqual`, dan `reverse`. Jika tidak diberi fungsi pembanding, `Comparator` menganggap nilai berupa string atau angka.

## Contoh Penggunaan

Seluruh contoh di bawah diambil dari tanda tangan fungsi dan komentar dokumentasi pada kode sumber. Path impor relatif terhadap lokasi berkas pemanggil.

### Klasifikasi dengan kNN

```js
import kNN from './src/algorithms/ml/knn/kNN';

const dataSet = [[0, 1], [3, 4], [5, 7]];
const labels = [1, 1, 2];
const toClassify = [5, 4];

// k bernilai 3 secara default (sebaiknya ganjil)
const kelas = kNN(dataSet, labels, toClassify, 3);
```

`kNN` melempar `Error` jika `dataSet`, `labels`, atau `toClassify` tidak diberikan.

### Pengurutan dengan callback

Setiap algoritma pengurutan mewarisi `Sort`, yang menerima objek callback opsional:

- `compareCallback`: fungsi pembanding kustom untuk semua perbandingan elemen
- `visitingCallback`: dipanggil setiap kali algoritma mengunjungi elemen berikutnya

```js
import MergeSort from './src/algorithms/sorting/merge-sort/MergeSort';

const sorter = new MergeSort({
  compareCallback: (a, b) => (a === b ? 0 : (a < b ? -1 : 1)),
  visitingCallback: (elemen) => { /* ... */ },
});

const hasil = sorter.sort([15, 8, 5, 12, 10]);
```

### Pohon rentang minimum dengan Prim

```js
import Graph from './src/data-structures/graph/Graph';
import GraphVertex from './src/data-structures/graph/GraphVertex';
import GraphEdge from './src/data-structures/graph/GraphEdge';
import prim from './src/algorithms/graph/prim/prim';

const vertexA = new GraphVertex('A');
const vertexB = new GraphVertex('B');
const vertexC = new GraphVertex('C');

const graph = new Graph(); // graf tak berarah (default)
graph
  .addEdge(new GraphEdge(vertexA, vertexB, 2))
  .addEdge(new GraphEdge(vertexB, vertexC, 4))
  .addEdge(new GraphEdge(vertexA, vertexC, 3));

const minimumSpanningTree = prim(graph);
```

### Trie

```js
import Trie from './src/data-structures/trie/Trie';

const trie = new Trie();
trie.addWord('cat');
trie.doesWordExist('cat'); // true
```

## Playground

Folder `src/playground` disediakan untuk bereksperimen dengan kode Anda sendiri:

1. Impor dependensi algoritma yang dibutuhkan di `src/playground/playground.js`.
2. Tulis kode Anda di dalam fungsi `playground()` (secara default fungsi ini mengembalikan `factorial(5)`).
3. Uji kode Anda melalui `src/playground/__test__/playground.test.js`.
4. Jalankan pengujian playground dengan:

```bash
npm test -- 'playground'
```

## Pengujian

Pengujian menggunakan [Jest](https://jestjs.io/). Berkas tes dikenali melalui pola `testRegex` pada `jest.config.js`:

```text
(/__tests__/.*|(\.|/)(test|spec))\.jsx?$
```

Konfigurasi penting pada `jest.config.js`:

- `bail: false`, `verbose: false`
- `collectCoverage: false` secara default; gunakan `npm run coverage` untuk laporan cakupan
- Laporan cakupan ditulis ke `./coverage/`
- Ambang batas cakupan global: `statements` 100%, `branches` 95%, `functions` 100%, `lines` 100%

Perintah yang berguna:

```bash
npm test                 # semua pengujian
npm run coverage         # pengujian + cakupan
npm run lint             # ESLint
npm run ci               # lint lalu coverage
```

## Kontribusi

Ringkasan dari `CONTRIBUTING.md`:

**Aturan umum**

- Ikuti format markdown dan kode yang sudah ada sebisa mungkin.
- Jalankan `npm run lint` dan `npm test` sebelum mengirim pull request.
- Pastikan **100%** kode Anda tercakup oleh pengujian.

**Menambahkan algoritma baru**

- Buat pull request yang **spesifik** dan **terfokus**. Misalnya, kirim satu pull request per algoritma ("Quick Sort", "Heap Sort", dan seterusnya), bukan beberapa sekaligus.
- Sertakan **README.md** untuk setiap algoritma beserta penjelasan dan tautan bacaan lanjutan.
- Jelaskan apa yang Anda lakukan di dalam kode menggunakan **komentar**.

**Menambahkan terjemahan baru**

- Buat berkas `README.xx-XX.md` di samping `README.md` utama, dengan `xx-XX` adalah kode locale dan negara/wilayah (contoh: `en-US`, `zh-CN`, `zh-TW`, `ko-KR`).
- Anda juga dapat menerjemahkan sub-folder lain dengan membuat berkas `README.xx-XX.md` terkait di masing-masing folder.

## Kode Etik

Proyek ini mengikuti Contributor Covenant. Lihat [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) untuk selengkapnya.

## Pendukung Proyek

Proyek ini dapat didukung melalui [GitHub Sponsors](https://github.com/sponsors/trekhleb) atau [Patreon](https://www.patreon.com/trekhleb). Daftar pendukung ada di [BACKERS.md](BACKERS.md).

## Lisensi

Dirilis di bawah [Lisensi MIT](LICENSE). Hak cipta (c) 2018 Oleksii Trekhleb.

## Penulis dan Tautan

- Penulis: Oleksii Trekhleb ([trekhleb.dev](https://trekhleb.dev))
- Repositori: <https://github.com/trekhleb/javascript-algorithms>
- Laporan masalah: <https://github.com/trekhleb/javascript-algorithms/issues>