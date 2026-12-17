# Awesome Go

A curated list of awesome Go frameworks, libraries and software, plus the static site generator that turns `README.md` into the published site at <https://awesome-go.com/>.

## Deskripsi Proyek

Repository ini memiliki dua peran:

1. **Daftar kurasi** — `README.md` berisi daftar paket dan proyek Go berkualitas tinggi yang dikelompokkan per kategori.
2. **Static site generator** — program Go di `main.go` membaca `README.md`, mengekstrak kategori dan tautan, mengambil metadata repositori (GitHub/GitLab), lalu menghasilkan situs statis di direktori `out/` menggunakan template di `tmpl/`.

Fitur utama yang dapat dipastikan dari kode sumber:

- Konversi Markdown ke HTML yang telah disanitasi (goldmark + bluemonday) melalui `pkg/markdown`.
- Pembuatan halaman indeks, halaman per kategori, dan halaman per proyek.
- Pembuatan `sitemap.xml` yang valid secara XML.
- Pembuatan slug mirip GitHub melalui `pkg/slug`.
- Pengambilan metadata repositori (bintang, fork, lisensi, bahasa, topik, tanggal push terakhir, open issues, status arsip) dari API GitHub/GitLab.
- Penulisan ulang tautan di halaman indeks agar mengarah ke halaman internal bila tersedia.
- Penyalinan aset statis (`tmpl/assets`, `tmpl/robots.txt`) ke direktori output.
- Pengujian kualitas daftar: urutan alfabet, tautan duplikat, format entri, kematangan repositori, dan audit repositori usang.

## Prasyarat

Dari `go.mod`:

- Go `1.26.0`
- Toolchain `go1.27.4`

Prasyarat lain yang tersirat dari kode:

- Koneksi jaringan ke API GitHub/GitLab untuk pengambilan metadata proyek.
- Variabel lingkungan opsional:
  - `GITHUB_API_TOKEN` — digunakan oleh `maturity_test.go`.
  - `OAUTH_TOKEN` — digunakan oleh `stale_repositories_test.go`.

## Instalasi

```bash
git clone https://github.com/avelino/awesome-go.git
cd awesome-go
go mod download
```

## Cara Penggunaan

### Menghasilkan situs statis

```bash
go run .
```

Perintah ini akan:

1. Menghapus dan membuat ulang direktori `out/`.
2. Merender `README.md` menjadi `out/index.html`.
3. Mengekstrak kategori dan proyek dari hasil render.
4. Mengambil metadata proyek.
5. Menulis halaman kategori dan halaman proyek.
6. Menulis `out/sitemap.xml`.
7. Menyalin aset statis dari `tmpl/assets` dan `tmpl/robots.txt` ke `out/`.

### Menjalankan pengujian

```bash
go test ./...
```

Audit khusus repositori usang:

```bash
go test -run ^TestStaleRepository$
```

### Pengujian kematangan repositori

```bash
GITHUB_API_TOKEN=<token> go test -run ^TestMaturity$
```

## Fitur Utama

- **Markdown → HTML tersanitasi** (`pkg/markdown/convert.go`): goldmark dengan ekstensi GFM, ID heading otomatis, dukungan inline HTML, lalu disanitasi dengan kebijakan allow-list bluemonday.
- **ID heading unik** (`IDGenerator`): heading duplikat mendapat sufiks numerik (`tools`, `tools-1`, `tools-2`).
- **Slug generator** (`pkg/slug/generator.go`): menghasilkan slug mirip GitHub, dengan menghapus karakter `/` sebelum slugify.
- **Halaman kategori** (`tmpl/category-index.tmpl.html`): menampilkan judul, deskripsi, dan daftar tautan kategori.
- **Halaman proyek** (`tmpl/project.tmpl.html`): menampilkan metadata repositori (bintang, fork, lisensi, bahasa, pembaruan terakhir, open issues, topik), breadcrumb, dan proyek terkait.
- **Halaman indeks** (`tmpl/index.tmpl.html`): menampilkan isi `README.md` yang sudah dirender.
- **Sitemap XML** (`tmpl/sitemap.tmpl.xml`): mencakup beranda, semua kategori, dan semua proyek.
- **Data terstruktur JSON-LD**: `WebSite` pada indeks, `CollectionPage` pada kategori, `SoftwareApplication` pada proyek.
- **Tema terang/gelap** melalui `prefers-color-scheme` di `tmpl/assets/awesome-go.css`.
- **Pengujian kualitas daftar** (`main_test.go`): urutan alfabet, tautan duplikat, format entri, dan pemeriksaan escape HTML.
- **Audit repositori usang** (`stale_repositories_test.go`): mendeteksi repositori yang hilang, dipindahkan, diarsipkan, atau tidak menerima commit selama lebih dari satu tahun, lalu membuat issue di repositori awesome-go.

## Panduan Kontribusi

Petunjuk lengkap ada di `CONTRIBUTING.md`. Ringkasan yang dapat dipastikan dari materi:

- Satu PR hanya menambah, menghapus, atau mengubah **satu item**.
- Item harus berada di kategori yang benar dan dalam **urutan alfabet**.
- Teks tautan harus berupa **nama proyek/paket yang tepat**.
- Deskripsi harus ringkas, non-promosional, dan **diakhiri titik**.
- Repositori harus memiliki:
  - riwayat minimal 5 bulan sejak commit pertama,
  - lisensi open source,
  - `go.mod`,
  - setidaknya satu rilis SemVer (`vX.Y.Z`).
- Dokumentasi berbahasa Inggris (README dan komentar doc pkg.go.dev).
- Cakupan pengujian ≥80% untuk paket non-data dan ≥90% untuk paket data (jika dapat diuji).
- Sertakan tautan pkg.go.dev dan laporan cakupan di badan PR.
- Kategori harus memiliki minimal 3 item.

Format entri yang benar:

```md
- [nama-proyek](https://github.com/org/project) - Deskripsi singkat dan jelas.
```

Panduan tambahan untuk kontribusi berbantuan LLM tersedia di `AGENTS.md`.

## Lisensi

MIT License — Copyright (c) 2014 Thiago Avelino. Lihat file `LICENSE` untuk teks lengkap.

## Kontak / Penulis

Daftar maintainer tercatat di file `MAINTAINERS`:

- Avelino (@avelino)
- Dmitri Shuralyov (@dmitshur)
- Bo-Yi Wu (@appleboy)
- Cássio Botaro (@cassiobotaro)
- Ceriath (@ceriath)
- Andy Pan (@panjf2000)
- Phani Rithvij (@phanirithvij)
- Yassine Benaid (@yassinebenaid)

Mantan maintainer (emeritus) juga tercantum di file tersebut.

## Badges

Tidak dapat dipastikan dari kode sumber. `README.md` tidak disertakan dalam materi yang diberikan.

## Metadata Paket

- **Nama modul**: `github.com/avelino/awesome-go`
- **Versi Go**: `1.26.0`
- **Toolchain**: `go1.27.4`
- **Dependensi langsung**:
  - `github.com/PuerkitoBio/goquery v1.13.0`
  - `github.com/avelino/slugify v0.0.0-20180501145920-855f152bd774`
  - `github.com/microcosm-cc/bluemonday v1.0.27`
  - `github.com/otiai10/copy v1.14.1`
  - `github.com/yuin/goldmark v1.8.7`
  - `golang.org/x/oauth2 v0.37.0`
- **Dependensi tidak langsung**: `andybalholm/cascadia`, `aymerick/douceur`, `gorilla/css`, `otiai10/mint`, `golang.org/x/net`, `golang.org/x/sync`, `golang.org/x/sys`, `golang.org/x/text` (versi masing-masing tercantum di `go.mod`).
- **Versi rilis paket**: Tidak dapat dipastikan dari kode sumber (tidak ada tag versi yang tercantum dalam materi).

## Arsitektur

```
.
├── main.go                     # Entry point generator situs statis
├── pkg/
│   ├── markdown/               # Konversi Markdown → HTML tersanitasi
│   └── slug/                   # Generator slug mirip GitHub
├── tmpl/
│   ├── assets/                 # CSS, font, favicon, sponsor
│   ├── index.tmpl.html         # Template halaman indeks
│   ├── category-index.tmpl.html# Template halaman kategori
│   ├── project.tmpl.html       # Template halaman proyek
│   ├── sitemap.tmpl.xml        # Template sitemap
│   └── robots.txt
├── out/                        # Output situs statis (dihasilkan, tidak dikomit)
├── *_test.go                   # Pengujian kualitas daftar, kematangan, dan stale
├── netlify.toml                # Konfigurasi deploy Netlify (publish: out/)
└── go.mod / go.sum             # Metadata modul dan dependensi
```

Alur pemrosesan di `buildStaticSite()`:

1. `dropCreateDir(outDir)` — bersihkan dan buat `out/`.
2. `renderIndex(readmePath, outIndexFile)` — render `README.md` ke HTML.
3. `extractCategories(doc)` — ekstrak kategori dari HTML hasil render.
4. `buildProjects(categories)` — bangun daftar proyek.
5. `fetchProjectMeta(projects)` — ambil metadata repositori.
6. `renderCategories(categories)` — tulis halaman kategori.
7. `renderProjects(projects)` — tulis halaman proyek.
8. `rewriteLinksInIndex(doc, categories)` — arahkan tautan indeks ke halaman internal.
9. `renderSitemap(categories, projects)` — tulis `sitemap.xml`.
10. Salin aset statis ke `out/`.

## Keamanan

Kebijakan keamanan tersedia di `SECURITY.md`. Laporan kerentanan harus dikirim secara privat melalui tab Security di repositori GitHub, bukan melalui issue atau PR publik.

## Kode Etik

Komunitas mengikuti `CODE_OF_CONDUCT.md`, yang diadaptasi dari Django Code of Conduct dan Geek Feminism Anti-Harassment Policy, dengan lisensi Creative Commons Attribution-ShareAlike.