# Gin

Gin adalah sebuah HTTP web framework yang ditulis dalam bahasa Go. Paket ini mengimplementasikan framework web bernama gin, sebagaimana dinyatakan pada dokumentasi paket (`doc.go`): "Package gin implements a HTTP web framework called gin."

Dokumentasi lebih lanjut tersedia di https://gin-gonic.com/.

## Daftar Isi

- [Deskripsi Proyek](#deskripsi-proyek)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Arsitektur](#arsitektur)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Lisensi](#lisensi)
- [Metadata Paket](#metadata-paket)

## Deskripsi Proyek

Gin adalah framework web HTTP untuk Go. Berdasarkan kode sumber, `Engine` adalah instance framework yang berisi muxer, middleware, dan pengaturan konfigurasi. Instance `Engine` dibuat melalui `New()` atau `Default()`.

`Default()` mengembalikan instance `Engine` dengan middleware `Logger` dan `Recovery` yang sudah terpasang. `New()` mengembalikan instance `Engine` kosong tanpa middleware, dengan konfigurasi default sebagai berikut:

- `RedirectTrailingSlash`: `true`
- `RedirectFixedPath`: `false`
- `HandleMethodNotAllowed`: `false`
- `ForwardedByClientIP`: `true`
- `UseRawPath`: `false`
- `UseEscapedPath`: `false`
- `UnescapePathValues`: `true`

## Instalasi

Repositori ini adalah modul Go dengan nama modul `github.com/gin-gonic/gin` (lihat `go.mod`). Perintah instalasi spesifik tidak tercantum dalam materi yang diberikan; namun karena ini adalah modul Go, paket dapat diimpor dengan path modul tersebut:

```go
import "github.com/gin-gonic/gin"
```

## Cara Penggunaan

Contoh penggunaan dasar diambil langsung dari dokumentasi paket (`doc.go`):

```go
package main

import "github.com/gin-gonic/gin"

func main() {
	r := gin.Default()
	r.GET("/ping", func(c *gin.Context) {
		c.JSON(200, gin.H{
			"message": "pong",
		})
	})
	r.Run() // listen and serve on 0.0.0.0:8080
}
```

`r.Run()` akan listen dan serve pada `0.0.0.0:8080` secara default. Berdasarkan `utils.go`, jika variabel lingkungan `PORT` didefinisikan, port tersebut akan digunakan; jika tidak, port `:8080` digunakan secara default.

## Fitur Utama

Berdasarkan struktur folder dan kode sumber yang tersedia, repositori ini mencakup komponen berikut:

- **Routing** — `Engine` dengan `RouterGroup`, mendukung `RedirectTrailingSlash`, `RedirectFixedPath`, `HandleMethodNotAllowed`, serta parameter path (`:param`) dan catch-all (`*param`) melalui `tree.go`.
- **Middleware** — `Logger()`, `Recovery()`, `BasicAuth()`, `BasicAuthForRealm()`, `BasicAuthForProxy()`, `ErrorLogger()`, `ErrorLoggerT()`.
- **Binding** — paket `binding` mendukung berbagai format: JSON, XML, YAML, TOML, BSON, MsgPack, Protobuf, Form, Multipart Form, Query, URI, Header, dan Plain text, dengan validator default (`default_validator.go`).
- **Rendering** — paket `render` mendukung HTML, JSON, XML, YAML, TOML, BSON, MsgPack, Protobuf, PDF, Text, Data, Reader, dan Redirect.
- **Codec JSON** — paket `codec/json` menyediakan dukungan untuk `encoding/json`, `go-json`, `jsoniter`, dan `sonic`.
- **Manajemen error** — tipe `Error` dengan `ErrorType` (Bind, Render, Private, Public, Any) serta koleksi `errorMsgs`.
- **Content negotiation** — melalui field `Accepted` pada `Context`.
- **Mode** — `DebugMode`, `ReleaseMode`, `TestMode`, diatur melalui `SetMode()` atau variabel lingkungan `GIN_MODE`.
- **File system** — `Dir()` dan `OnlyFilesFS` untuk menyajikan file statis dengan opsi menonaktifkan directory listing.
- **HTTP/2 dan HTTP/3** — dukungan h2c (`UseH2C`) serta dukungan eksperimental HTTP/3 menggunakan `quic-go` (tercatat pada CHANGELOG v1.11.0).
- **Penyimpanan metadata context** — `Set`, `Get`, `MustGet`, serta getter bertipe (`GetString`, `GetInt`, `GetBool`, `GetFloat64`, `GetTime`, `GetDuration`, `GetError`, dan lainnya).
- **Paket `ginS`** — wrapper global untuk `Engine` yang diinisialisasi melalui `sync.OnceValue`.

## Prasyarat

- **Go 1.26.0** — dinyatakan pada `go.mod` (`go 1.26.0`).
- Berdasarkan `debug.go`, Gin memerlukan Go 1.25+ (konstanta `ginSupportMinGoVer = 25` dan pesan peringatan "Now Gin requires Go 1.25+.").

## Arsitektur

Struktur folder repositori mencerminkan pemisahan komponen berikut:

```
├── binding/     # Logika binding request ke struct (JSON, XML, YAML, TOML, BSON, MsgPack, Protobuf, Form, Query, URI, Header, Plain)
├── codec/json/  # Implementasi codec JSON (api, go_json, jsoniter, sonic)
├── ginS/        # Wrapper global untuk Engine
├── internal/    # Utilitas internal (bytesconv, fs)
├── render/      # Logika rendering response (HTML, JSON, XML, YAML, TOML, BSON, MsgPack, Protobuf, PDF, Text, Data, Reader, Redirect)
├── testdata/    # Data pengujian (certificate, protoexample, template)
├── auth.go      # Middleware Basic Auth dan Proxy Auth
├── context.go   # Tipe Context dan method-nya
├── debug.go     # Fungsi debug dan pengecekan mode
├── doc.go       # Dokumentasi paket dan contoh penggunaan
├── errors.go    # Tipe Error dan koleksi errorMsgs
├── fs.go        # File system (Dir, OnlyFilesFS)
├── gin.go       # Tipe Engine, New(), Default(), dan konfigurasi
├── logger.go    # Middleware Logger dan konfigurasinya
├── mode.go      # Mode debug/release/test
├── path.go      # Utilitas pembersihan path
├── recovery.go  # Middleware Recovery
├── response_writer.go  # Implementasi ResponseWriter
├── routergroup.go      # RouterGroup dan registrasi route
├── tree.go      # Implementasi pohon routing
├── utils.go     # Fungsi utilitas (Bind, WrapF, WrapH, H, dll.)
└── version.go   # Konstanta Version
```

## Panduan Kontribusi

Repositori menyertakan file `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md`, namun isi kedua file tersebut tidak disertakan dalam materi kode sumber yang diberikan. Petunjuk kontribusi spesifik tidak dapat dipastikan dari kode sumber.

Tersedia `Makefile` dengan target berikut (berdasarkan isi `Makefile`):

- `make test` — menjalankan pengujian
- `make fmt` — memformat kode dengan `gofmt -s`
- `make fmt-check` — memeriksa format kode
- `make vet` — menjalankan `go vet`
- `make lint` — menjalankan `golint`
- `make misspell` — memperbaiki salah ejaan
- `make misspell-check` — memeriksa salah ejaan
- `make tools` — memasang tool `golint` dan `misspell`
- `make help` — menampilkan bantuan (target default)

## Lisensi

Repositori ini dilisensikan di bawah **MIT License**. Lihat file `LICENSE`:

> The MIT License (MIT)
>
> Copyright (c) 2014-present Manuel Martínez-Almeida

## Metadata Paket

- **Nama modul:** `github.com/gin-gonic/gin`
- **Versi:** `v1.12.0` (konstanta `Version` pada `version.go`)
- **Ekosistem:** Go
- **Versi Go:** `1.26.0` (pada `go.mod`)

### Dependensi Langsung

Berdasarkan `go.mod`:

- `github.com/bytedance/sonic v1.15.0`
- `github.com/gin-contrib/sse v1.1.0`
- `github.com/go-playground/validator/v10 v10.30.3`
- `github.com/goccy/go-json v0.10.6`
- `github.com/goccy/go-yaml v1.19.2`
- `github.com/json-iterator/go v1.1.12`
- `github.com/mattn/go-isatty v0.0.20`
- `github.com/modern-go/reflect2 v1.0.2`
- `github.com/pelletier/go-toml/v2 v2.2.4`
- `github.com/quic-go/quic-go v0.60.0`
- `github.com/stretchr/testify v1.12.1`
- `github.com/ugorji/go/codec v1.3.1`
- `go.mongodb.org/mongo-driver/v2 v2.5.0`
- `golang.org/x/net v0.60.0`
- `google.golang.org/protobuf v1.36.11`

Daftar lengkap dependensi tidak langsung tersedia pada `go.mod` dan `go.sum`.

## Kontak / Penulis

Lisensi mencantumkan hak cipta: **Copyright (c) 2014-present Manuel Martínez-Almeida**. Informasi kontak lain tidak tercatat dalam materi yang diberikan.

## Badges

Tidak dapat dipastikan dari kode sumber. Repositori menyertakan `codecov.yml` dengan konfigurasi Codecov (target cakupan proyek 99%, patch 99%), namun URL badge tidak tercantum dalam materi.