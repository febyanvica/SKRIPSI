# awesome-go

Daftar kurasi (*curated list*) framework, pustaka, dan perangkat lunak Go yang dikelola komunitas, beserta generator situs statis yang mengubah daftar tersebut menjadi situs web ([awesome-go.com](https://awesome-go.com/)).

[![Mentioned in Awesome Go](https://awesome.re/mentioned-badge.svg)](https://github.com/avelino/awesome-go)

> **Catatan dokumentasi:** README ini disusun hanya dari kode sumber, struktur folder, dan metadata yang tersedia. Bagian yang tidak dapat dipastikan ditandai dengan jelas. Isi daftar kurasi itu sendiri (file `README.md` yang dibaca oleh generator) tidak termasuk dalam materi yang dianalisis.

## Daftar Isi

- [Deskripsi Proyek](#deskripsi-proyek)
- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Metadata Paket](#metadata-paket)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Keamanan](#keamanan)
- [Lisensi](#lisensi)
- [Kontak / Penulis](#kontak--penulis)

## Deskripsi Proyek

Repositori ini memiliki dua tujuan (berdasarkan `AGENTS.md` dan `main.go`):

1. Memelihara daftar sumber daya Go hasil kurasi pada file `README.md`.
2. Menghasilkan situs statis dari daftar tersebut dengan menjalankan `go run .`. Generator membaca `README.md`, membangun halaman beranda, halaman kategori, dan halaman proyek, lalu menuliskan hasilnya ke direktori `out/` menggunakan templat di `tmpl/`.

Daftar ini dikurasi dengan standar kualitas tertentu (lihat [CONTRIBUTING.md](CONTRIBUTING.md)) dan dikelola oleh komunitas, bukan oleh satu pihak saja.

## Fitur Utama

Fitur generator situs yang terlihat dari kode:

- **Konversi Markdown ke HTML** dengan [goldmark](https://github.com/yuin/goldmark) (ekstensi GFM, ID heading otomatis mirip GitHub), lalu disanitasi dengan [bluemonday](https://github.com/microcosm-cc/bluemonday) menggunakan kebijakan *allow-list*.
- **Ekstraksi kategori dan tautan** dari HTML hasil konversi menggunakan [goquery](https://github.com/PuerkitoBio/goquery).
- **Halaman kategori** (`tmpl/category-index.tmpl.html`) pada `/<slug-kategori>/`.
- **Halaman proyek** (`tmpl/project.tmpl.html`) pada `/<slug-kategori>/<slug-proyek>/`, yang dapat menampilkan metadata repositori (bintang, fork, lisensi, bahasa, push terakhir, isu terbuka, topik) dan daftar proyek terkait dalam kategori yang sama.
- **Metadata repositori** (`RepoMeta`) yang diambil dari API GitHub/GitLab (menurut komentar pada kode). Detail cara pengambilannya: *tidak dapat dipastikan dari kode sumber*, karena fungsi `fetchProjectMeta` tidak termasuk dalam bagian `main.go` yang tersedia.
- **Pembuatan sitemap** (`sitemap.xml`) dari templat `tmpl/sitemap.tmpl.xml`, dengan nilai yang di-escape sebagai XML.
- **Data terstruktur SEO**: meta tag Open Graph dan Twitter, tag kanonik, serta JSON-LD (`CollectionPage` untuk kategori, dengan *breadcrumb*).
- **Keamanan keluaran HTML**: halaman dirender dengan `html/template` sehingga nilai dari `README.md` di-escape sesuai konteks. Ada pengujian yang memastikan masukan berbahaya (misalnya `<script>` atau URL `javascript:`) tidak menjadi markup aktif.
- **Dukungan tema terang/gelap** (`<meta name="color-scheme" content="light dark">`) dan `robots.txt` yang mengizinkan semua perayap.
- **Penyalinan aset statis** (`tmpl/assets` dan `tmpl/robots.txt`) apa adanya ke `out/`.

Fitur pengujian kualitas daftar (berupa Go test):

- Urutan alfabetis entri (`TestAlpha`).
- Deteksi tautan duplikat (`TestDuplicatedLinks`).
- Format entri `* [tautan] - deskripsi.` (`TestSeparator`).
- Pemeriksaan kematangan repositori, yaitu minimal 5 bulan riwayat commit (`TestMaturity`, `maturity_test.go`).
- Audit repositori basi/tidak aktif, termasuk pembuatan isu otomatis (`TestStaleRepository`, `stale_repositories_test.go`).

## Prasyarat

- **Go** sesuai `go.mod`: `go 1.26.0` dengan `toolchain go1.27.4`.
- Koneksi internet untuk pengujian yang memanggil API GitHub (`TestMaturity`, `TestStaleRepository`).
- Opsional, token akses (dibaca dari variabel lingkungan pada kode uji):
  - `GITHUB_API_TOKEN` untuk `TestMaturity`.
  - `OAUTH_TOKEN` untuk `TestStaleRepository` (tanpa token, klien tanpa autentikasi digunakan).
- Node.js 20 hanya diperlukan untuk skrip GitHub Action di `.github/scripts` (menurut `AGENTS.md`; file tersebut tidak termasuk dalam materi yang diberikan).

Sistem operasi yang didukung: *tidak dapat dipastikan dari kode sumber*.

## Instalasi

```bash
git clone https://github.com/avelino/awesome-go.git
cd awesome-go
go mod download
```

Tidak ada langkah instalasi lain yang tercatat. Proyek ini tidak memiliki rilis berversi; hanya cabang `main` dan situs hasil publikasinya yang didukung (lihat `SECURITY.md`).

## Cara Penggunaan

### Menghasilkan situs statis

```bash
go run .
```

Perintah ini menghapus dan membuat ulang direktori `out/`, membaca `README.md`, lalu menghasilkan:

- `out/index.html` (beranda)
- `out/<slug-kategori>/index.html` (halaman kategori)
- halaman proyek per entri
- `out/sitemap.xml`
- salinan `tmpl/assets` dan `tmpl/robots.txt`

Keluaran `out/` tidak di-commit; jangan menambahkan file di bawah `out/` ke repositori (lihat `AGENTS.md`).

### Menjalankan pengujian

```bash
# seluruh pengujian
go test ./...

# hanya audit repositori basi (mirip workflow terjadwal)
go test -run ^TestStaleRepository$
```

CI menjalankan `go test main_test.go main.go` pada setiap push/PR (menurut `AGENTS.md`).

### Penerapan (deployment)

`netlify.toml` mengatur direktori publikasi `out/` dan memakai plugin `@netlify/plugin-lighthouse`. Menurut `AGENTS.md`, workflow `site-deploy.yaml` membangun dan men-deploy situs ke Netlify setiap push ke `main`.

### Menambahkan entri ke daftar

Format entri yang benar:

```md
- [nama-proyek](https://github.com/org/project) - Deskripsi singkat dan jelas.
```

Aturan lengkap ada di [Panduan Kontribusi](#panduan-kontribusi).

## Arsitektur

```
.
├── main.go                       # Generator situs statis (titik masuk)
├── main_test.go                  # Uji format daftar, render, dan keamanan keluaran
├── maturity_test.go              # Uji kematangan repositori (>= 5 bulan)
├── stale_repositories_test.go    # Audit repositori basi + pembuatan isu
├── pkg/
│   ├── markdown/                 # Konversi Markdown -> HTML tersanitasi (+ generator ID heading)
│   └── slug/                     # Pembuat slug mirip GitHub
├── tmpl/
│   ├── index.tmpl.html           # Templat beranda
│   ├── category-index.tmpl.html  # Templat halaman kategori
│   ├── project.tmpl.html         # Templat halaman proyek
│   ├── sitemap.tmpl.xml          # Templat sitemap
│   ├── robots.txt
│   └── assets/                   # CSS (awesome-go.css, normalize.css), font, favicon, sponsor
├── netlify.toml                  # Konfigurasi publikasi Netlify
├── AGENTS.md                     # Panduan kontribusi untuk model bahasa
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── COVERAGE.md                   # Contoh workflow cakupan kode
├── SECURITY.md
├── MAINTAINERS
├── LICENSE
├── go.mod
└── go.sum
```

Alur kerja generator (`buildStaticSite` di `main.go`):

1. Hapus dan buat ulang `out/`.
2. Render `README.md` menjadi `out/index.html` (`renderIndex`).
3. Parse HTML dengan goquery dan ekstrak kategori dari daftar isi `#contents`.
4. Bangun daftar proyek dan ambil metadata repositori.
5. Render halaman kategori dan halaman proyek.
6. Tulis ulang tautan di beranda ke halaman internal bila halamannya ada.
7. Render `sitemap.xml`.
8. Salin aset statis ke `out/`.

> Rincian `renderIndex`, `buildProjects`, `fetchProjectMeta`, dan `renderProjects` *tidak dapat dipastikan dari kode sumber* karena `main.go` pada materi yang diberikan terpotong setelah fungsi `rewriteLinksInIndex`.

Struktur data utama: `Link`, `Category`, `RepoMeta`, `Project`, dan `SitemapData`.

## Metadata Paket

| Kunci | Nilai |
|-------|-------|
| Modul | `github.com/avelino/awesome-go` |
| Versi Go | `1.26.0` (toolchain `go1.27.4`) |
| Versi paket | Tidak ada rilis berversi (lihat `SECURITY.md`) |

**Dependensi langsung**

| Paket | Versi |
|-------|-------|
| `github.com/PuerkitoBio/goquery` | v1.13.0 |
| `github.com/avelino/slugify` | v0.0.0-20180501145920-855f152bd774 |
| `github.com/microcosm-cc/bluemonday` | v1.0.27 |
| `github.com/otiai10/copy` | v1.14.1 |
| `github.com/yuin/goldmark` | v1.8.7 |
| `golang.org/x/oauth2` | v0.37.0 |

**Dependensi tidak langsung**

| Paket | Versi |
|-------|-------|
| `github.com/andybalholm/cascadia` | v1.3.4 |
| `github.com/aymerick/douceur` | v0.2.0 |
| `github.com/gorilla/css` | v1.0.1 |
| `github.com/otiai10/mint` | v1.6.3 |
| `golang.org/x/net` | v0.62.0 |
| `golang.org/x/sync` | v0.24.0 |
| `golang.org/x/sys` | v0.49.0 |
| `golang.org/x/text` | v0.43.0 |

## Panduan Kontribusi

Proyek ini dibuat dan dipelihara oleh komunitas. Untuk menambah, menghapus, atau mengubah entri, kirim *pull request*. Baca [CONTRIBUTING.md](CONTRIBUTING.md) dengan saksama. Ringkasannya:

**Daftar periksa singkat**

- Satu PR hanya menambah, menghapus, atau mengubah **satu entri**.
- Entri berada di **kategori yang benar** dan **berurutan alfabetis**.
- Teks tautan adalah **nama persis proyek/paket**.
- Deskripsi **ringkas, tidak promosi, dan diakhiri titik**.
- Repositori memiliki riwayat minimal **5 bulan**, **lisensi sumber terbuka**, `go.mod`, dan minimal satu rilis **SemVer** (`vX.Y.Z`).
- Dokumentasi berbahasa Inggris (README dan komentar dokumentasi pkg.go.dev untuk API publik).
- Cakupan pengujian **≥80%** (paket non-data) atau **≥90%** (paket data), bila berlaku.
- Sertakan tautan **pkg.go.dev** dan **laporan cakupan** pada isi PR.
- Kategori harus memiliki minimal **3 entri**.

**Contoh isi PR**

```md
Forge link: https://github.com/org/project
pkg.go.dev: https://pkg.go.dev/github.com/org/project
Coverage: https://app.codecov.io/gh/org/project
```

**Pemeriksaan otomatis dan proses review**

- CI menjalankan pemeriksaan yang memblokir (misalnya repo dapat diakses, `go.mod` ada, rilis SemVer ada, tidak ada tautan duplikat, urutan alfabetis, format entri) dan pemeriksaan non-blokir berupa peringatan. Daftar lengkapnya ada di `CONTRIBUTING.md`.
- Setiap PR harus ditinjau minimal satu [maintainer](MAINTAINERS). Maintainer menunggu 15 hari untuk respons sebelum PR ditutup.
- Keputusan diambil secara konsensus oleh kelompok maintainer.
- Penghapusan entri baru diterapkan setelah tertunda minimal 7 hari.

**Untuk perubahan kode Go** (menurut `AGENTS.md`)

- Gunakan `gofmt` dan gaya Go idiomatis; dokumentasikan API yang diekspor.
- Pertahankan cakupan ≥80% untuk paket non-data dan ≥90% untuk paket data.
- Jalankan `go test ./...` sebelum mengirim perubahan.
- Gunakan bahasa Inggris Amerika untuk kode dan komentar.

Semua peserta diharapkan mengikuti [Kode Etik](CODE_OF_CONDUCT.md).

## Keamanan

Laporkan kerentanan secara privat melalui [GitHub Security Advisories](https://github.com/avelino/awesome-go/security/advisories/new). Jangan membuka isu atau PR publik untuk masalah keamanan. Kerentanan pada pustaka yang terdaftar harus dilaporkan ke maintainer pustaka tersebut. Detail ada di [SECURITY.md](SECURITY.md).

## Lisensi

Proyek ini dilisensikan di bawah **MIT License**. Hak cipta (c) 2014 Thiago Avelino. Lihat berkas [LICENSE](LICENSE).

## Kontak / Penulis

Hak cipta dipegang oleh Thiago Avelino. Maintainer aktif (dari berkas `MAINTAINERS`):

- Avelino ([@avelino](https://github.com/avelino))
- Dmitri Shuralyov ([@dmitshur](https://github.com/dmitshur))
- Bo-Yi Wu ([@appleboy](https://github.com/appleboy))
- Cássio Botaro ([@cassiobotaro](https://github.com/cassiobotaro))
- Ceriath ([@ceriath](https://github.com/ceriath))
- Andy Pan ([@panjf2000](https://github.com/panjf2000))
- Phani Rithvij ([@phanirithvij](https://github.com/phanirithvij))
- Yassine Benaid ([@yassinebenaid](https://github.com/yassinebenaid))

Maintainer emeritus (terima kasih): Duke ([@dukex](https://github.com/dukex)), Dobrosław Żybort ([@matrixik](https://github.com/matrixik)), Dean Karn ([@joeybloggs](https://github.com/joeybloggs)), Kirill Danshin ([@kirillDanshin](https://github.com/kirillDanshin)), Felipe Oliveira ([@felipeweb](https://github.com/felipeweb)), dan Jessica Temporal ([@jtemporal](https://github.com/jtemporal)).

Untuk diskusi dan saran, buka isu di [repositori GitHub](https://github.com/avelino/awesome-go). Alamat surel maintainer tercantum di berkas `MAINTAINERS`.

Daftar kontributor: <https://github.com/avelino/awesome-go/graphs/contributors>