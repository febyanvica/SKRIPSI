# JavaScript Algorithms and Data Structures

Repositori ini berisi contoh-contoh algoritma dan struktur data populer yang diimplementasikan menggunakan JavaScript. Proyek ini bertujuan untuk membantu pembelajaran ilmu komputer, persiapan wawancara teknis, dan pemahaman mendalam tentang cara kerja berbagai algoritma serta struktur data.

## Prasyarat

Sebelum menjalankan proyek ini, pastikan lingkungan Anda telah memenuhi persyaratan berikut:
- **Node.js**: versi `>=22.0.0`
- **npm**: versi `>=10.0.0`

## Instalasi dan Cara Penggunaan

Klon repositori ini dan instal dependensi yang diperlukan:

```bash
git clone https://github.com/trekhleb/javascript-algorithms.git
cd javascript-algorithms
npm install
```

### Perintah CLI (Scripts)

Berikut adalah beberapa perintah yang tersedia untuk pengujian dan pengembangan:

- **Menjalankan seluruh tes**:
  ```bash
  npm test
  ```
- **Menjalankan tes dengan cakupan kode (coverage)**:
  ```bash
  npm run coverage
  ```
- **Memeriksa gaya kode (linting)**:
  ```bash
  npm run lint
  ```
- **Menjalankan CI (linting + coverage)**:
  ```bash
  npm run ci
  ```

### Playground

Anda dapat bereksperimen dan menguji algoritma Anda sendiri di dalam file `src/playground/playground.js`. Untuk menjalankan tes pada playground:
```bash
npm test -- 'playground'
```

## Fitur Utama (Struktur Data & Algoritma)

### Struktur Data
Implementasi struktur data dapat ditemukan di dalam direktori `src/data-structures/`:
- **Bloom Filter**
- **Deque** (Double-ended Queue)
- **Disjoint Set** (Union-Find)
- **Doubly Linked List**
- **Graph** (Berarah & Tidak Berarah)
- **Hash Table**
- **Heap** (MinHeap & MaxHeap)
- **Linked List**
- **LRU Cache**
- **Priority Queue**
- **Queue**
- **Stack**
- **Tree** (Binary Search Tree, AVL Tree)
- **Trie**

### Algoritma
Implementasi algoritma dikategorikan ke dalam direktori `src/algorithms/`:
- **Graph**: Prim's Algorithm, Kruskal's Algorithm, Dijkstra's Algorithm, Depth-First Search (Graph Bridges).
- **Sorting**: Heap Sort, Merge Sort, Quick Sort, Radix Sort, Shell Sort.
- **Machine Learning**: k-Means Clustering, k-Nearest Neighbors (kNN).
- **Math & Bits**: Bit Manipulation (getBit, setBit, clearBit, multiply, dll), Factorial, Fibonacci, Square Root (Newton's method), Liu Hui's π Algorithm, Radian/Degree Conversion.
- **String**: Rabin-Karp (String Search).
- **Sets**: Power Set (Backtracking, Bitwise, Cascading).
- **Kategori Lainnya**: Cryptography, Image Processing, Search, Statistics, Stack, Uncategorized.

## Arsitektur Proyek

Struktur folder repositori ini dirancang untuk memisahkan struktur data, algoritma, utilitas, dan area bermain (playground):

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

## Panduan Kontribusi

Silakan baca file [CONTRIBUTING.md](CONTRIBUTING.md) untuk mengetahui proses pengiriman pull request.

**Aturan Umum:**
- Usahakan untuk mengikuti format markdown dan kode yang sudah ada.
- Jangan lupa menjalankan `npm run lint` dan `npm test` sebelum mengirimkan pull request.
- Pastikan **100%** kode Anda tertutup oleh tes (test coverage).

**Menambahkan Algoritma Baru:**
- Buat pull request yang **spesifik** dan **terfokus** (misalnya satu PR untuk "Quick Sort", PR lain untuk "Heap Sort").
- Sertakan file `README.md` untuk setiap algoritma yang berisi **penjelasan** dan **tautan** ke bacaan lebih lanjut.
- Jelaskan apa yang Anda lakukan di dalam kode menggunakan **komentar**.

**Menambahkan Terjemahan:**
- Buat file `README.xx-XX.md` baru di samping file `README.md` utama (contoh: `zh-CN`, `ko-KR`).

## Kode Etik (Code of Conduct)

Proyek ini menganut [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). Dengan berpartisipasi, Anda diharapkan untuk menjaga kode etik ini.

## Dukungan & Pendukung (Backers)

Anda dapat mendukung proyek ini melalui ❤️️ [GitHub Sponsors](https://github.com/sponsors/trekhleb) atau ❤️️ [Patreon](https://www.patreon.com/trekhleb).

Daftar pendukung dapat dilihat di [BACKERS.md](BACKERS.md).

## Lisensi

Proyek ini dilisensikan di bawah **MIT License** - lihat file [LICENSE](LICENSE) untuk detail lebih lanjut.

## Kontak / Penulis

- **Penulis**: Oleksii Trekhleb
- **Website**: [trekhleb.dev](https://trekhleb.dev)
- **Repository**: [github.com/trekhleb/javascript-algorithms](https://github.com/trekhleb/javascript-algorithms)
- **Issues / Bug Tracker**: [GitHub Issues](https://github.com/trekhleb/javascript-algorithms/issues)

## Metadata Paket

- **Nama Paket**: `javascript-algorithms-and-data-structures`
- **Versi**: `0.0.4`
- **Deskripsi**: Algorithms and data-structures implemented on JavaScript
- **Kata Kunci**: computer-science, cs, algorithms, data-structures, javascript, algorithm, javascript-algorithms, sorting-algorithms, graph, tree, interview, interview-preparation
- **Dependensi Pengembangan Utama**: Jest (Testing), ESLint (Linting), Husky (Git Hooks), Babel (Transpiling).