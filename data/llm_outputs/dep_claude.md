# dep

**Dep** adalah alat untuk mengelola dependensi pada proyek Go. Kode sumbernya berada di `github.com/golang/dep`.

> Catatan: README ini disusun hanya dari kode sumber yang diberikan (sebagian repositori terpotong karena batas ukuran). Bagian yang tidak dapat dipastikan ditandai secara eksplisit.

## Daftar Isi

- [Deskripsi](#deskripsi)
- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Berkas Konfigurasi](#berkas-konfigurasi)
- [Arsitektur](#arsitektur)
- [Pengembangan](#pengembangan)
- [Kontribusi](#kontribusi)
- [Metadata Paket](#metadata-paket)
- [Lisensi](#lisensi)
- [Penulis](#penulis)

## Deskripsi

Dep dijalankan lewat perintah `dep` dan mengelola dependensi proyek Go. Pesan bantuan bawaannya berbunyi: *"Dep is a tool for managing dependencies for Go projects"*.

Dep menggunakan dua berkas di akar proyek:

- `Gopkg.toml` (manifest), tempat Anda menyatakan constraint dependensi.
- `Gopkg.lock`, hasil penyelesaian (solving) dependensi.

Penyelesaian versi dilakukan oleh pustaka internal `gps`, yang dideskripsikan di kode sebagai *"a Go packaging solver library"*.

## Fitur Utama

- **Perintah CLI** (dari `commandList()` di `cmd/dep/main.go`): `init`, `status`, `ensure`, `prune`, `version`, dan `check`.
- **Manifest `Gopkg.toml`** dengan bagian `constraint`, `override`, `required`, `ignored`, `noverify`, `prune`, dan metadata.
- **Lock file `Gopkg.lock`** yang menyimpan metadata penyelesaian (`solve-meta`) dan daftar `projects`.
- **Pemangkasan (prune) `vendor`** dengan opsi `non-go`, `go-tests`, dan `unused-packages`.
- **Verifikasi isi `vendor`** lewat paket `gps/verify` (digest, perbandingan lock, dan pengecekan kepuasan lock).
- **Importer dari alat lain**: `glide`, `glock`, `godep`, `govend`, `govendor`, `gvt`, dan `vndr` (di `internal/importers`).
- **Cache sumber** yang mendukung penyimpanan berbasis BoltDB (`gps/source_cache_bolt*.go`).
- **Pembacaan berkas netrc** untuk autentikasi ke repositori privat (CHANGELOG v0.5.2).
- **Visualisasi graf dependensi** (`cmd/dep/graphviz.go`).
- **Profiling** lewat flag `-cpuprofile`, `-memprofile`, `-memprofilerate`, `-mutexprofile`, dan `-mutexprofilefraction`.
- **Rilis multi-platform** lewat skrip `hack/build-all.bash`. CHANGELOG menyebut rilis untuk arsitektur `arm`, `armv6`, `s390x`, dan `ppc`.

## Prasyarat

- **Go toolchain.** Versi minimum tidak dapat dipastikan dari kode sumber yang diberikan. Sebagai petunjuk, CI Windows (`appveyor.yml`) memakai Go `1.9`, dan CHANGELOG v0.5.1 menyebut pengujian CI terhadap go1.11.
- **Perangkat VCS** sesuai repositori dependensi Anda. `appveyor.yml` memasang `bzr` dan memakai Mercurial, selain Git.
- **`curl` atau `wget`** jika memakai `install.sh`.
- Sistem operasi yang didukung oleh `install.sh`: `darwin`, `linux`, `freebsd`, dan `windows` (lewat mingw, msys, atau cygwin).
- Arsitektur yang didukung oleh `install.sh`: `amd64`, `386`, `ppc64`, `ppc64le`, `s390x`, `arm`, dan `arm64`.

## Instalasi

### Lewat skrip instalasi

```sh
curl https://raw.githubusercontent.com/golang/dep/master/install.sh | sh
```

Variabel lingkungan opsional untuk skrip ini:

| Variabel | Fungsi |
|---|---|
| `INSTALL_DIRECTORY` | Direktori tujuan instalasi. Bawaan: `$GOPATH/bin`. |
| `DEP_RELEASE_TAG` | Tag rilis yang dipasang. Bawaan: rilis terbaru. |
| `DEP_OS` | Menimpa deteksi OS (terutama untuk pengujian). |
| `DEP_ARCH` | Menimpa deteksi arsitektur (terutama untuk pengujian). |

### Dari sumber (via Makefile)

```sh
make build     # go fmt, lalu build dan salin hasil ke ./dep
make install   # build, lalu salin ./dep ke $GOPATH/bin
```

Binary rilis juga tersedia di <https://github.com/golang/dep/releases>.

## Cara Penggunaan

Format umum: `dep [command]`. Contoh yang ditampilkan oleh bantuan bawaan:

```sh
dep init                                # menyiapkan proyek baru
dep ensure                              # memasang dependensi proyek
dep ensure -update                      # memperbarui versi terkunci semua dependensi
dep ensure -add github.com/pkg/errors   # menambahkan dependensi ke proyek
```

Perintah lain:

```sh
dep status          # melihat status dependensi
dep check           # memeriksa sinkronisasi manifest, lock, dan vendor
dep prune           # memangkas isi vendor
dep version         # menampilkan versi
dep help [command]  # bantuan untuk perintah tertentu
```

> Deskripsi rinci tiap perintah dan flag-nya berada di `cmd/dep/doc.go` dan `website/`. Bagian itu tidak tersedia utuh dalam materi yang diberikan, sehingga tidak diuraikan di sini.

## Berkas Konfigurasi

Contoh `Gopkg.toml` dari repositori ini sendiri:

```toml
[[constraint]]
  name = "github.com/Masterminds/semver"
  branch = "2.x"

[[constraint]]
  name = "github.com/Masterminds/vcs"
  version = "1.11.0"

[prune]
  non-go = true
  go-tests = true
  unused-packages = true
```

Tipe bagian yang divalidasi oleh `manifest.go`:

| Bagian | Tipe TOML |
|---|---|
| `constraint`, `override` | array of tables |
| `required`, `ignored`, `noverify` | daftar string |
| `prune` | tabel boolean |
| `prune.project` | array of tables |
| metadata | tabel |

Nama berkas: `Gopkg.toml` (`ManifestName`) dan `Gopkg.lock` (`LockName`).

## Arsitektur

```
.
├── cmd/dep/            # CLI: init, ensure, status, prune, check, version, graphviz
├── gps/                # Solver dependensi (Go packaging solver)
│   ├── pkgtree/        # Analisis pohon paket dan reach map
│   ├── verify/         # Digest, lockdiff, dan kepuasan lock
│   ├── paths/          # Utilitas path
│   └── internal/pb/    # Kode internal (protobuf)
├── internal/
│   ├── importers/      # Importer: glide, glock, godep, govend, govendor, gvt, vndr
│   ├── feedback/       # Pelaporan perbedaan lock dan umpan balik
│   └── fs/             # Utilitas sistem berkas
├── hack/               # Skrip build, test, lint, dan validasi lisensi
├── website/            # Situs dokumentasi (Docusaurus)
├── testdata/           # Data uji (lock, manifest, analyzer, dll.)
├── context.go          # Konteks eksekusi dep
├── project.go          # Deteksi dan pemuatan proyek
├── manifest.go         # Parsing dan penulisan Gopkg.toml
├── lock.go             # Parsing dan penulisan Gopkg.lock
├── analyzer.go         # Analisis dependensi proyek
├── txn_writer.go       # Penulisan transaksional manifest, lock, dan vendor
└── Makefile
```

Alur kerja secara umum: `cmd/dep` memuat proyek (`project.go`, `context.go`), membaca manifest dan lock, lalu menyerahkan penyelesaian versi ke `gps`. Hasilnya ditulis kembali sebagai `Gopkg.lock` dan isi `vendor`.

## Pengembangan

Target `Makefile`:

| Target | Fungsi |
|---|---|
| `make` (default) | `build`, `validate`, lalu `test` |
| `make get-deps` | Memasang `golint` dan `staticcheck` |
| `make build` | Format kode dan build biner untuk platform saat ini |
| `make validate` | Menjalankan `dep check`, lint, dan validasi lisensi |
| `make test` | Menjalankan `hack/test.bash` |
| `make install` | Menyalin biner ke `$GOPATH/bin` |
| `make docusaurus` | Menjalankan situs dokumentasi lewat Docker di port 3000 |

Skrip pendukung di `hack/`: `build-all.bash`, `coverage.bash`, `lint.bash`, `test.bash`, `validate-gofmt.bash`, dan `validate-licence.bash`.

Situs dokumentasi (`website/`) memakai skrip npm `start`, `build`, dan `publish-gh-pages`.

## Kontribusi

Repositori memiliki `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, dan `MAINTAINERS.md`. Isinya tidak termasuk dalam materi yang diberikan, jadi silakan merujuk langsung ke berkas-berkas tersebut. Dari kode sumber yang terlihat:

- Jalankan `make validate` dan `make test` sebelum mengirim perubahan.
- Setiap berkas Go memuat header hak cipta dan lisensi, dan ini diperiksa oleh `hack/validate-licence.bash`.

## Metadata Paket

| Item | Nilai |
|---|---|
| Nama | `dep` (`github.com/golang/dep`) |
| Versi terbaru di CHANGELOG | v0.5.4 (13 Juni 2019) |
| Ekosistem | Go |

Dependensi langsung (dari `Gopkg.toml`):

| Paket | Constraint |
|---|---|
| `github.com/Masterminds/semver` | branch `2.x` |
| `github.com/Masterminds/vcs` | `1.11.0` |
| `github.com/pelletier/go-toml` | `1.2.0` |
| `github.com/pkg/errors` | `0.8.0` |
| `github.com/boltdb/bolt` | `1.0.0` |
| `github.com/jmank88/nuts` | `0.3.0` |

Dependensi pengembangan situs dokumentasi (`website/package.json`): `docusaurus ^1.0.5`, `babel-preset-env ^1.6.1`, `babel-preset-react ^6.24.1`, dan `react ^15.6.2`.

## Lisensi

Setiap berkas sumber menyatakan: *"Use of this source code is governed by a BSD-style license that can be found in the LICENSE file."* Berkas `LICENSE` berawal dengan `Copyright (c) 2014 The Go Authors`, dan repositori juga menyertakan berkas `PATENTS`. Teks lengkap lisensi tidak tersedia utuh dalam materi yang diberikan, jadi silakan lihat berkas `LICENSE` dan `PATENTS`.

## Penulis

Hak cipta dipegang oleh **The Go Authors**. Daftar penulis dan kontributor induk dirujuk di berkas `AUTHORS` dan `CONTRIBUTORS`, yang menunjuk ke distribusi utama Go. Informasi kontak khusus tidak dapat dipastikan dari kode sumber.

## Badge

Tidak dapat dipastikan dari kode sumber. Satu-satunya konfigurasi CI yang terlihat adalah `appveyor.yml`, tetapi nama akun atau proyeknya tidak tercantum.