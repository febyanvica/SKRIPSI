# Awesome Go

[![Mentioned in Awesome Go](https://awesome.re/mentioned-badge.svg)](https://github.com/avelino/awesome-go)

Daftar kurasi komunitas tentang framework, library, dan software Go yang luar biasa. Proyek ini juga merupakan generator situs statis yang mengubah README.md menjadi website yang dapat dinavigasi dengan halaman kategori dan proyek individual.

## 📋 Daftar Isi

- [Tentang Proyek](#tentang-proyek)
- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Testing](#testing)
- [Kontribusi](#kontribusi)
- [Maintainers](#maintainers)
- [Lisensi](#lisensi)

## 🎯 Tentang Proyek

**awesome-go** adalah dua hal dalam satu:

1. **Daftar Kurasi**: Kumpulan sumber daya Go berkualitas tinggi yang dipilih oleh komunitas, mencakup framework, library, dan tools.
2. **Generator Situs Statis**: Tool yang dibangun dengan Go untuk mengubah daftar markdown menjadi website yang dapat dijelajahi dengan halaman kategori dan detail proyek.

Situs web dihasilkan dari `README.md` dan di-deploy ke [awesome-go.com](https://awesome-go.com).

## ✨ Fitur Utama

- **Konversi Markdown ke HTML**: Menggunakan goldmark dengan dukungan GitHub Flavored Markdown (GFM)
- **Sanitasi HTML**: Output HTML disanitasi menggunakan bluemonday untuk mencegah XSS
- **Pembuatan Halaman Kategori**: Setiap kategori memiliki halaman index sendiri
- **Halaman Proyek Individual**: Setiap proyek memiliki halaman detail dengan metadata dari GitHub/GitLab
- **Slug Generation**: Membuat URL-friendly slugs mirip dengan GitHub
- **Sitemap XML**: Generate sitemap otomatis untuk SEO
- **Structured Data**: JSON-LD untuk setiap halaman (WebSite, CollectionPage, SoftwareApplication)
- **Metadata Fetching**: Mengambil stars, forks, license, topics, dan informasi lainnya dari repository
- **Stale Repository Detection**: Test otomatis untuk mendeteksi repository yang tidak aktif
- **Dark Mode Support**: CSS dengan dukungan light/dark mode otomatis
- **Responsive Design**: Tampilan optimal di semua ukuran layar

## 🔧 Prasyarat

- **Go**: Versi 1.26.0 atau lebih baru (toolchain go1.27.4)
- **Git**: Untuk clone repository
- **Akses Internet**: Untuk fetch metadata dari GitHub/GitLab API (opsional)

## 📦 Instalasi

### Clone Repository

```bash
git clone https://github.com/avelino/awesome-go.git
cd awesome-go
```

### Install Dependencies

```bash
go mod download
```

Dependencies utama:
- `github.com/PuerkitoBio/goquery` v1.13.0 - HTML parsing dan manipulation
- `github.com/yuin/goldmark` v1.8.7 - Markdown parser
- `github.com/microcosm-cc/bluemonday` v1.0.27 - HTML sanitizer
- `github.com/avelino/slugify` - Slug generation
- `github.com/otiai10/copy` v1.14.1 - File copying utility
- `golang.org/x/oauth2` v0.37.0 - OAuth2 authentication

## 🚀 Cara Penggunaan

### Build Situs Statis

```bash
go run .
```

Perintah ini akan:
1. Membaca `README.md`
2. Mengkonversi markdown ke HTML
3. Mengekstrak kategori dan proyek
4. Fetch metadata dari GitHub/GitLab (jika tersedia)
5. Generate halaman HTML untuk setiap kategori dan proyek
6. Membuat sitemap.xml
7. Copy static assets ke direktori `out/`

Output akan tersedia di direktori `out/`.

### Menjalankan Test

```bash
# Jalankan semua test
go test ./...

# Jalankan test spesifik untuk stale repositories
go test -run ^TestStaleRepository$

# Jalankan test maturity
go test -run ^TestMaturity$
```

### Environment Variables (Opsional)

Untuk meningkatkan rate limit GitHub API:

```bash
export GITHUB_API_TOKEN=your_token_here
# atau
export OAUTH_TOKEN=your_token_here
```

## 🏗️ Arsitektur

```
awesome-go/
├── main.go                      # Entry point, orchestrator
├── pkg/
│   ├── markdown/
│   │   ├── convert.go          # Markdown to HTML conversion
│   │   └── convert_test.go
│   └── slug/
│       ├── generator.go        # Slug generation
│       └── generator_test.go
├── tmpl/
│   ├── assets/                 # CSS, fonts, favicon
│   ├── index.tmpl.html         # Template halaman utama
│   ├── category-index.tmpl.html # Template halaman kategori
│   ├── project.tmpl.html       # Template halaman proyek
│   ├── sitemap.tmpl.xml        # Template sitemap
│   └── robots.txt
├── README.md                    # Daftar kurasi (source of truth)
├── CONTRIBUTING.md              # Panduan kontribusi
├── CODE_OF_CONDUCT.md           # Kode etik
├── SECURITY.md                  # Kebijakan keamanan
├── AGENTS.md                    # Panduan untuk LLM contributors
├── COVERAGE.md                  # Panduan code coverage
├── MAINTAINERS                  # Daftar maintainers
├── go.mod                       # Go module definition
└── go.sum                       # Dependency checksums
```

### Alur Kerja Generator

1. **Parse README.md** → Konversi ke HTML menggunakan goldmark
2. **Extract Categories** → Parse struktur heading dan list dari HTML
3. **Build Projects** → Buat objek Project untuk setiap link
4. **Fetch Metadata** → Ambil informasi dari GitHub/GitLab API
5. **Render Pages** → Generate HTML menggunakan templates
6. **Rewrite Links** → Update link di index.html ke halaman internal
7. **Generate Sitemap** → Buat sitemap.xml untuk SEO
8. **Copy Assets** → Salin file statis ke output directory

## 🧪 Testing

Proyek ini memiliki coverage test yang komprehensif:

- **Unit Tests**: Untuk semua package (`pkg/markdown`, `pkg/slug`)
- **Integration Tests**: Untuk main functionality
- **Quality Checks**:
  - Alphabetical order validation
  - Duplicate link detection
  - Separator format validation
  - XSS prevention testing
  - JSON-LD validation
  - Sitemap XML validation

Coverage requirements:
- ≥80% untuk non-data packages
- ≥90% untuk data packages

## 🤝 Kontribusi

Kami sangat menghargai kontribusi dari komunitas! Silakan baca [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan lengkap.

### Quick Checklist

- [ ] Satu PR untuk satu item (tambah/hapus/ubah)
- [ ] Item dalam kategori yang benar dan urutan alfabetis
- [ ] Link text adalah nama paket/proyek yang tepat
- [ ] Deskripsi singkat, non-promosional, diakhiri dengan titik
- [ ] Repository memiliki: minimal 5 bulan history, open source license, `go.mod`, dan minimal satu SemVer release
- [ ] Dokumentasi dalam bahasa Inggris
- [ ] Test coverage sesuai guideline

### Quality Standards

Untuk masuk dalam daftar, proyek harus:
- Memiliki minimal 5 bulan history sejak commit pertama
- Memiliki open source license
- Aktif maintained dengan commit rutin
- Terdokumentasi dengan baik (README, pkg.go.dev)
- Memiliki test coverage yang memadai
- Memiliki minimal satu release versioned (vX.Y.Z)

### Menambahkan Item

```markdown
- [project-name](https://github.com/org/project) - Short, clear description.
```

## 👥 Maintainers

Proyek ini dikelola oleh komunitas dengan bantuan dari:

- **Avelino** (@avelino)
- **Dmitri Shuralyov** (@dmitshur)
- **Bo-Yi Wu** (@appleboy)
- **Cássio Botaro** (@cassiobotaro)
- **Ceriath** (@ceriath)
- **Andy Pan** (@panjf2000)
- **Phani Rithvij** (@phanirithvij)
- **Yassine Benaid** (@yassinebenaid)

Lihat [MAINTAINERS](MAINTAINERS) untuk daftar lengkap.

## 🔒 Keamanan

Jika Anda menemukan kerentanan keamanan, silakan laporkan secara privat melalui [GitHub Security Advisories](https://github.com/avelino/awesome-go/security/advisories/new).

Lihat [SECURITY.md](SECURITY.md) untuk kebijakan keamanan lengkap.

## 📄 Lisensi

Proyek ini dilisensikan di bawah **MIT License**.

Copyright (c) 2014 Thiago Avelino

Lihat [LICENSE](LICENSE) untuk detail lengkap.

## 🔗 Links

- **Website**: https://awesome-go.com
- **Repository**: https://github.com/avelino/awesome-go
- **Contributors**: https://github.com/avelino/awesome-go/graphs/contributors
- **Issues**: https://github.com/avelino/awesome-go/issues

---

Dibuat dengan ❤️ oleh komunitas Go