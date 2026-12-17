# dep

`dep` adalah alat manajemen dependensi untuk proyek Go. Repositori ini berisi implementasi CLI `dep` beserta library solver dependensi `gps` (Go packaging solver) yang digunakan untuk menganalisis, menyelesaikan, dan memverifikasi dependensi proyek Go.

## Deskripsi Proyek

Berdasarkan kode sumber, `dep` menyediakan:

- Perintah CLI untuk menginisialisasi proyek, memasang dependensi, memperbarui versi terkunci, menambahkan dependensi, memeriksa status, dan memvalidasi konsistensi.
- Format manifest `Gopkg.toml` dan lock file `Gopkg.lock` (konstanta `ManifestName = "Gopkg.toml"` dan `LockName = "Gopkg.lock"` pada `manifest.go` dan `lock.go`).
- Library solver `gps` yang digunakan untuk menyelesaikan graf dependensi.
- Verifikasi isi direktori `vendor` terhadap digest yang tersimpan di lock file (lihat `verify.CheckDepTree` pada `project.go`).
- Pruning direktori `vendor` berdasarkan opsi `prune` pada manifest.
- Impor konfigurasi dari tool manajemen dependensi lain (terlihat dari folder `internal/importers` yang mencakup `glide`, `glock`, `godep`, `govend`, `govendor`, `gvt`, dan `vndr`).

## Instalasi

### Menggunakan skrip instalasi

Repositori menyediakan `install.sh` yang mengunduh dan memasang rilis `dep` terbaru:

```sh
curl https://raw.githubusercontent.com/golang/dep/master/install.sh | sh
```

Skrip ini mendukung variabel lingkungan berikut (sesuai komentar pada `install.sh`):

- `INSTALL_DIRECTORY` (opsional): default ke `$GOPATH/bin`
- `DEP_RELEASE_TAG` (opsional): default mengambil rilis terbaru
- `DEP_OS` (opsional): nilai OS tertentu (terutama untuk pengujian)
- `DEP_ARCH` (opsional): nilai ARCH tertentu (terutama untuk pengujian)

Skrip akan gagal jika platform tidak didukung. Platform yang ditangani oleh skrip meliputi `darwin`, `linux`, `freebsd`, serta Windows melalui `mingw*`, `msys*`, dan `cygwin*`; arsitektur yang ditangani meliputi `amd64`, `386`, `ppc64`, `ppc64le`, `s390x`, `arm`, dan `arm64`. Catatan: `ppc64` dan `ppc64le` hanya didukung pada Linux menurut skrip.

### Build dari sumber

`Makefile` menyediakan target berikut:

```sh
make build      # go fmt ./... lalu ./hack/build-all.bash, menyalin binary ke ./dep
make install    # menyalin ./dep ke $(GOBIN)
make test       # build lalu ./hack/test.bash
make validate   # build, build licenseok, ./dep check, lint, validasi lisensi
make get-deps   # go get -u golang.org/x/lint/golint honnef.co/go/tools/cmd/staticcheck
```

## Penggunaan

### Perintah CLI

Daftar perintah diambil dari `commandList()` pada `cmd/dep/main.go`:

- `dep init` — menyiapkan proyek baru
- `dep status` — menampilkan status dependensi
- `dep ensure` — memasang dependensi proyek
- `dep prune` — (terdaftar sebagai perintah; menurut `CHANGELOG.md` v0.4.0, `dep prune` diabsorbsi ke `dep ensure`)
- `dep version` — menampilkan versi
- `dep check` — memeriksa apakah imports, `Gopkg.toml`, `Gopkg.lock`, dan `vendor` sinkron

Contoh yang tercantum pada `examples` di `cmd/dep/main.go`:

```sh
dep init                                  # set up a new project
dep ensure                                # install the project's dependencies
dep ensure -update                        # update the locked versions of all dependencies
dep ensure -add github.com/pkg/errors     # add a dependency to the project
```

Bantuan umum:

```sh
dep -h
dep help [command]
```

### Variabel lingkungan

Dari `cmd/dep/main.go` dan `context.go`:

- `DEPCACHEDIR` — lokasi cache; default `$GOPATH/pkg/dep`
- `DEPCACHEAGE` — durasi maksimum validitas data cache (diparse dengan `time.ParseDuration`); `<=0` berarti tidak menggunakan cache
- `DEPNOLOCK` — jika di-set, locking file dinonaktifkan (`DisableLocking`)
- `DEPPROJECTROOT` — menimpa deduksi root proyek (`ExplicitRoot`)

### Format manifest `Gopkg.toml`

Berdasarkan `manifest.go`, manifest mendukung field berikut:

- `constraint` — array of tables dengan field `name`, `branch`, `revision`, `version`, `source`
- `override` — array of tables dengan field yang sama
- `ignored` — list of strings
- `required` — list of strings
- `noverify` — list of strings
- `prune` — tabel boolean dengan `unused-packages`, `non-go`, `go-tests`, serta `project` (array of tables)

Contoh `Gopkg.toml` dari repositori ini:

```toml
[[constraint]]
  name = "github.com/Masterminds/semver"
  branch = "2.x"

[[constraint]]
  name = "github.com/Masterminds/vcs"
  version = "1.11.0"

[[constraint]]
  name = "github.com/pelletier/go-toml"
  version = "1.2.0"

[[constraint]]
  name = "github.com/pkg/errors"
  version = "0.8.0"

[[constraint]]
  name = "github.com/boltdb/bolt"
  version = "1.0.0"

[[constraint]]
  name = "github.com/jmank88/nuts"
  version = "0.3.0"

[prune]
  non-go = true
  go-tests = true
  unused-packages = true
```

### Format lock `Gopkg.lock`

Berdasarkan `lock.go`, lock berisi `solve-meta` (`analyzer-name`, `analyzer-version`, `solver-name`, `solver-version`, `input-imports`) dan daftar `projects` (`name`, `branch`, `revision`, `version`, `source`, `packages`, `pruneopts`, `digest`).

## Fitur Utama

- Manajemen dependensi berbasis manifest `Gopkg.toml` dan lock `Gopkg.lock`.
- Solver dependensi (`gps`) dengan kemampuan backtracking (terlihat pada `gps/trace.go` dan `gps/solver.go`).
- Verifikasi digest isi `vendor` terhadap lock (`verify.CheckDepTree`).
- Pruning `vendor`: nested vendor dirs, unused packages, non-Go files, dan Go test files (`gps/prune.go`).
- Impor dari tool lain: glide, glock, godep, govend, govendor, gvt, vndr (`internal/importers`).
- Cache sumber dengan opsi BoltDB (`gps/source_cache_bolt.go`).
- Output status dalam format tabel, JSON, dan template (`cmd/dep/status.go`, `CHANGELOG.md`).
- Perintah `check` untuk mendeteksi ketidaksinkronan imports, manifest, lock, dan vendor.
- Dukungan `noverify` untuk mempertahankan file berlebih di `vendor`.
- Dukungan `DEPPROJECTROOT` untuk menetapkan root proyek secara eksplisit.

## Prasyarat

- Ekosistem Go (repositori ini adalah proyek Go; `Gopkg.toml` dan folder `gps` menunjukkan penggunaan Go modules era GOPATH).
- `GOPATH` harus dapat dideteksi; `Ctx.DetectProjectGOPATH` mencari GOPATH yang memuat root proyek.
- Berdasarkan `CHANGELOG.md` v0.5.0: dukungan Go 1.8 dihentikan dan CI diuji terhadap Go 1.10; v0.5.1 menambahkan CI terhadap Go 1.11. `appveyor.yml` menggunakan `GOVERSION: 1.9` untuk Windows.
- Untuk instalasi via `install.sh`: `curl` atau `wget` diperlukan; `GOBIN` harus ada.

Versi minimum Go secara pasti: **Tidak dapat dipastikan dari kode sumber** (hanya tersedia informasi dari changelog dan CI).

## Panduan Kontribusi

Repositori menyediakan file `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `MAINTAINERS.md`, serta skrip di folder `hack/`:

- `hack/test.bash` — menjalankan pengujian
- `hack/lint.bash` — linting
- `hack/coverage.bash` — cakupan
- `hack/validate-gofmt.bash` — validasi format
- `hack/validate-licence.bash` — validasi header lisensi
- `hack/build-all.bash` — build lintas platform
- `hack/licenseok/main.go` — pemeriksa header lisensi

`Makefile` menyediakan target `validate` dan `test` yang menjalankan skrip-skrip tersebut. Detail isi `CONTRIBUTING.md` tidak tersedia dalam materi yang diberikan.

## Lisensi

Lisensi BSD 3-Clause, sesuai file `LICENSE`:

> Copyright (c) 2014 The Go Authors. All rights reserved.
>
> Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met: ...

File `PATENTS` juga disertakan (Additional IP Rights Grant (Patents)).

## Kontak / Penulis

- `AUTHORS` menyatakan: "This source code refers to The Go Authors for copyright purposes. The master list of authors is in the main Go distribution, visible at http://tip.golang.org/AUTHORS."
- `CONTRIBUTORS` menyatakan: "This source code was written by the Go contributors. The master list of contributors is in the main Go distribution, visible at http://tip.golang.org/CONTRIBUTORS."
- `MAINTAINERS.md` ada di repositori, tetapi isinya tidak tersedia dalam materi yang diberikan.

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada badge yang terlihat pada materi yang diberikan).

## Metadata Paket

Tidak ada file metadata paket (misalnya `go.mod`) yang ditemukan dalam materi. Informasi dependensi yang dapat dipastikan berasal dari `Gopkg.toml`:

| Dependensi | Constraint |
|---|---|
| `github.com/Masterminds/semver` | branch `2.x` |
| `github.com/Masterminds/vcs` | version `1.11.0` |
| `github.com/pelletier/go-toml` | version `1.2.0` |
| `github.com/pkg/errors` | version `0.8.0` |
| `github.com/boltdb/bolt` | version `1.0.0` |
| `github.com/jmank88/nuts` | version `0.3.0` |

Dependensi lain yang terlihat pada import kode sumber antara lain `github.com/golang/dep` (modul itu sendiri), `github.com/golang/dep/gps`, `github.com/golang/dep/gps/paths`, `github.com/golang/dep/gps/pkgtree`, `github.com/golang/dep/gps/verify`, dan `github.com/golang/dep/internal/fs`.

Nama paket: `dep`. Versi: **Tidak dapat dipastikan dari kode sumber** (hanya tersedia riwayat versi pada `CHANGELOG.md`, dengan rilis terbaru yang tercatat adalah v0.5.4).

## Arsitektur

Struktur folder mencerminkan pembagian berikut:

- `cmd/dep/` — implementasi CLI: `main.go` (parsing argumen, dispatch perintah), `init.go`, `ensure.go`, `status.go`, `check.go`, `prune.go`, `version.go`, `graphviz.go`, `root_analyzer.go`, `gopath_scanner.go`, `feature_flags.go`, `failures.go`.
- `gps/` — library solver dependensi: `solver.go`, `selection.go`, `solution.go`, `constraint.go`, `manifest.go`, `lock.go`, `source.go`, `source_manager.go`, `source_cache*.go`, `vcs_*.go`, `deduce.go`, `discovery.go`, `satisfy.go`, `trace.go`, `typed_radix.go`, `version_queue.go`.
  - `gps/paths/` — utilitas import path.
  - `gps/pkgtree/` — representasi package tree, `ignored_ruleset.go`, `reachmap.go`.
  - `gps/verify/` — verifikasi digest dan lock (`digest.go`, `lock.go`, `lockdiff.go`, `locksat.go`).
  - `gps/internal/pb/` — (isi tidak tersedia dalam materi).
- `internal/` — paket internal:
  - `feedback/` — feedback dan `lockdiff.go`.
  - `fs/` — utilitas filesystem (`fs.go`, `rename.go`, `rename_windows.go`).
  - `importers/` — importer konfigurasi dari tool lain (`base`, `glide`, `glock`, `godep`, `govend`, `govendor`, `gvt`, `importertest`, `vndr`, `importers.go`).
- Root package `dep` — `analyzer.go`, `context.go`, `lock.go`, `manifest.go`, `project.go`, `txn_writer.go`, serta `doc.go` yang menyatakan: "Package dep is a prototype dependency management library."
- `hack/` — skrip build, test, lint, coverage, validasi lisensi.
- `website/` — situs dokumentasi berbasis Docusaurus (`package.json` mendefinisikan skrip `docusaurus-start`, `docusaurus-build`, `docusaurus-publish`, dll., dengan devDependencies `docusaurus ^1.0.5`, `babel-preset-env ^1.6.1`, `babel-preset-react ^6.24.1`, `react ^15.6.2`).
- `testdata/` — data uji untuk analyzer, lock, manifest, rootfind, dan txn_writer.

Alur kerja utama (berdasarkan kode): `Ctx.LoadProject` menemukan root proyek, membaca `Gopkg.toml` dan `Gopkg.lock`, membangun `RootPackageTree`, lalu perintah seperti `ensure`/`status`/`check` menggunakan `gps.SourceManager` dan solver untuk menyelesaikan serta memverifikasi dependensi ke direktori `vendor`.