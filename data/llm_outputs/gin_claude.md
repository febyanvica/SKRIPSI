# Gin

![Versi](https://img.shields.io/badge/versi-v1.12.0-blue)
![Go](https://img.shields.io/badge/Go-1.26.0%20(go.mod)-00ADD8?logo=go&logoColor=white)
![Lisensi](https://img.shields.io/badge/lisensi-MIT-green)

Gin adalah framework web HTTP untuk bahasa Go (`github.com/gin-gonic/gin`). Dokumentasi resmi: <https://gin-gonic.com/>.

> Catatan: README ini disusun hanya dari kode sumber, struktur folder, dan metadata yang tersedia. Bagian yang tidak dapat dipastikan ditandai secara eksplisit.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Metadata Paket](#metadata-paket)
- [Pengembangan dan Kontribusi](#pengembangan-dan-kontribusi)
- [Lisensi](#lisensi)
- [Penulis dan Kontak](#penulis-dan-kontak)

## Fitur Utama

Daftar berikut diturunkan dari kode yang tersedia (`gin.go`, `auth.go`, `mode.go`, `logger.go`, `recovery.go`, `errors.go`, `utils.go`, `ginS/gins.go`, `CHANGELOG.md`, dan nama berkas di folder `binding/` serta `render/`).

- **Engine dan routing**: `gin.New()` (tanpa middleware) dan `gin.Default()` (dengan middleware Logger dan Recovery). Metode HTTP yang dibungkus di paket `ginS`: `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `OPTIONS`, `HEAD`, `QUERY`, `Any`, dan `Handle`, ditambah `Group` untuk pengelompokan rute.
- **Middleware**: `Use(...)`, plus middleware bawaan `Logger`, `LoggerWithFormatter`, `LoggerWithWriter`, `LoggerWithConfig`, `Recovery`, `CustomRecovery`, `RecoveryWithWriter`, dan `CustomRecoveryWithWriter`.
- **Basic Auth**: `BasicAuth`, `BasicAuthForRealm`, dan `BasicAuthForProxy`. Identitas pengguna tersimpan di konteks melalui `gin.AuthUserKey`.
- **Opsi konfigurasi `Engine`**: `RedirectTrailingSlash`, `RedirectFixedPath`, `HandleMethodNotAllowed`, `ForwardedByClientIP`, `RemoteIPHeaders`, `TrustedPlatform` (`PlatformGoogleAppEngine`, `PlatformCloudflare`, `PlatformFlyIO`), `UseRawPath`, `UseEscapedPath`, `UnescapePathValues`, `RemoveExtraSlash`, `MaxMultipartMemory` (bawaan 32 MB), `ReadHeaderTimeout` (bawaan 10 detik), `UseH2C`, dan `ContextWithFallback`.
- **Handler 404/405 kustom**: `NoRoute` dan `NoMethod`.
- **Template HTML**: `LoadHTMLGlob`, `LoadHTMLFiles`, `LoadHTMLFS`, `SetHTMLTemplate`, `SetFuncMap`, dan `Delims`.
- **File statis**: `Static`, `StaticFile`, `StaticFS`, serta `OnlyFilesFS` / `Dir(root, listDirectory)` untuk mematikan daftar isi direktori.
- **Menjalankan server**: `Run`, `RunTLS`, `RunUnix`, dan `RunFd` (terlihat di `ginS`). Dukungan HTTP/3 bersifat *eksperimental* menurut `CHANGELOG.md` (v1.11.0), memakai `quic-go`. Dukungan h2c lewat `UseH2C`.
- **Binding** (dari nama berkas di `binding/`): JSON, XML, YAML, TOML, form, multipart form, query, URI, header, MessagePack, Protocol Buffers, BSON, dan plain; validasi memakai `go-playground/validator`.
- **Rendering** (dari nama berkas di `render/`): JSON, XML, YAML, TOML, MessagePack, Protocol Buffers, BSON, HTML, teks, data mentah, PDF, reader, dan redirect.
- **Pustaka JSON dapat dipilih** (folder `codec/json`): dependensi `sonic`, `goccy/go-json`, dan `json-iterator/go` tercantum di `go.mod`. Cara memilihnya (misalnya build tag) tidak dapat dipastikan dari materi yang diberikan.
- **Context**: `Next`, `Abort`, `AbortWithStatus`, `AbortWithStatusJSON`, `AbortWithError`, `Error`, `Set`/`Get`/`MustGet`, serta pengambil bertipe (`GetString`, `GetInt`, `GetBool`, `GetTime`, `GetDuration`, `GetError`, dan lainnya).
- **Penanganan error**: tipe `ErrorTypeBind`, `ErrorTypeRender`, `ErrorTypePrivate`, `ErrorTypePublic`, dan `ErrorTypeAny`.
- **Mode operasi**: `debug`, `release`, `test`, diatur lewat `gin.SetMode(...)` atau variabel lingkungan `GIN_MODE`.
- **Utilitas**: `gin.H` (alias `map[string]any`), `WrapF`, `WrapH`, dan `Bind`.
- **Paket `ginS`**: akses ke satu engine global (dibuat lewat `gin.Default()`) tanpa membuat instance sendiri.

## Prasyarat

- **Go**: `go.mod` menyatakan `go 1.26.0`. Namun pesan peringatan di `debug.go` dan `CHANGELOG.md` menyebut dukungan "Go 1.25+". Versi minimum yang tepat **tidak dapat dipastikan** dari materi ini; gunakan versi yang dinyatakan di `go.mod` jika ingin aman.
- Sistem operasi: tidak ada pembatasan yang terlihat dalam materi.

## Instalasi

Perintah berikut mengikuti konvensi modul Go dan path modul di `go.mod` (`github.com/gin-gonic/gin`):

```bash
go get github.com/gin-gonic/gin
```

Lalu impor di kode Anda:

```go
import "github.com/gin-gonic/gin"
```

## Cara Penggunaan

Contoh minimal (dari dokumentasi paket di `doc.go`):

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

### Mode release

Mode dapat diatur lewat variabel lingkungan atau kode:

```bash
GIN_MODE=release go run main.go
```

```go
gin.SetMode(gin.ReleaseMode)
```

### Basic Auth

Berdasarkan signature `BasicAuth(accounts Accounts) HandlerFunc` di `auth.go`:

```go
authorized := r.Group("/admin", gin.BasicAuth(gin.Accounts{
	"user": "password",
}))
authorized.GET("/secret", func(c *gin.Context) {
	user := c.MustGet(gin.AuthUserKey).(string)
	c.JSON(200, gin.H{"user": user})
})
```

### Paket `ginS`

```go
import "github.com/gin-gonic/gin/ginS"

func main() {
	ginS.GET("/ping", func(c *gin.Context) {
		c.String(200, "pong")
	})
	ginS.Run()
}
```

> Contoh Basic Auth dan `ginS` di atas disusun dari signature fungsi yang terlihat pada kode; metode `Context` seperti `JSON` dan `String` berada di bagian `context.go` yang tidak sepenuhnya tersedia dalam materi (lihat [Keterbatasan Materi](#keterbatasan-materi)).

## Arsitektur

```
gin
├── binding/      Pengikatan data request ke struct (JSON, XML, YAML, TOML, form, query, URI, header, dll.) + validator
├── render/       Penulisan response dalam berbagai format (JSON, XML, HTML, protobuf, BSON, dll.)
├── codec/json/   Abstraksi pustaka JSON (sonic, go-json, jsoniter)
├── ginS/         Wrapper engine global berbasis gin.Default()
├── internal/
│   ├── bytesconv/  Utilitas konversi byte/string
│   └── fs/         Utilitas file system internal
├── testdata/     Sertifikat, template, protobuf contoh, dan berkas uji
├── gin.go        Engine, opsi konfigurasi, template, handler 404/405
├── routergroup.go, tree.go, path.go   Routing: grup rute, radix tree, normalisasi path
├── context.go    Context per-request
├── auth.go       Middleware Basic Auth
├── logger.go, recovery.go   Middleware Logger dan Recovery
├── errors.go, mode.go, debug.go, utils.go, fs.go, version.go
├── Makefile, codecov.yml, go.mod, go.sum
└── CHANGELOG.md, BENCHMARKS.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, LICENSE
```

Deskripsi per folder di atas adalah kesimpulan dari nama berkas dan isi yang terlihat; isi sebagian berkas (misalnya `routergroup.go` dan `binding/`) tidak disertakan dalam materi.

## Metadata Paket

| Item | Nilai |
| --- | --- |
| Modul | `github.com/gin-gonic/gin` |
| Versi (`version.go`) | `v1.12.0` |
| Direktif Go (`go.mod`) | `go 1.26.0` |
| Ekosistem | Go modules |

**Dependensi langsung** (`go.mod`):

| Modul | Versi |
| --- | --- |
| `github.com/bytedance/sonic` | v1.15.0 |
| `github.com/gin-contrib/sse` | v1.1.0 |
| `github.com/go-playground/validator/v10` | v10.30.3 |
| `github.com/goccy/go-json` | v0.10.6 |
| `github.com/goccy/go-yaml` | v1.19.2 |
| `github.com/json-iterator/go` | v1.1.12 |
| `github.com/mattn/go-isatty` | v0.0.20 |
| `github.com/modern-go/reflect2` | v1.0.2 |
| `github.com/pelletier/go-toml/v2` | v2.2.4 |
| `github.com/quic-go/quic-go` | v0.60.0 |
| `github.com/stretchr/testify` | v1.12.1 |
| `github.com/ugorji/go/codec` | v1.3.1 |
| `go.mongodb.org/mongo-driver/v2` | v2.5.0 |
| `golang.org/x/net` | v0.60.0 |
| `google.golang.org/protobuf` | v1.36.11 |

Dependensi tidak langsung (`// indirect`) juga tercantum di `go.mod` (misalnya `bytedance/gopkg`, `cloudwego/base64x`, `gabriel-vasile/mimetype`, `golang.org/x/crypto`, `golang.org/x/sys`, `golang.org/x/text`); lihat berkas tersebut untuk daftar lengkap.

## Pengembangan dan Kontribusi

Repositori memiliki `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md`, tetapi isinya **tidak termasuk** dalam materi yang diberikan. Silakan baca kedua berkas tersebut sebelum berkontribusi.

Target `Makefile` yang tersedia:

| Perintah | Fungsi |
| --- | --- |
| `make test` | Menjalankan tes pada paket `gin`, `ginS`, `binding`, `render` dengan profil cakupan |
| `make fmt` | Memformat kode dengan `gofmt -s` |
| `make fmt-check` | Memeriksa format tanpa mengubah berkas |
| `make vet` | Menjalankan `go vet` |
| `make lint` | Menjalankan `golint` pada semua paket |
| `make misspell` / `make misspell-check` | Memperbaiki / memeriksa salah ketik |
| `make tools` | Memasang `golint` dan `misspell` |
| `make help` | Menampilkan bantuan |

Konfigurasi `codecov.yml` menetapkan target cakupan proyek dan patch sebesar 99%, dan mewajibkan CI lulus (`require_ci_to_pass: true`).

## Lisensi

Dirilis di bawah [Lisensi MIT](LICENSE). Hak cipta (c) 2014-sekarang Manuel Martínez-Almeida.

## Penulis dan Kontak

- Hak cipta pada `LICENSE` dan header berkas: Manuel Martínez-Almeida; `version.go` menyebut "Gin Core Team".
- Situs: <https://gin-gonic.com/>
- Repositori: <https://github.com/gin-gonic/gin> (berdasarkan path modul dan tautan di `CHANGELOG.md`).
- Alamat surel atau kanal kontak resmi: tidak dapat dipastikan dari kode sumber.

## Keterbatasan Materi

Materi sumber terpotong oleh batas 150.000 karakter. Berkas seperti `routergroup.go`, `response_writer.go`, sebagian besar `binding/`, `render/`, `codec/json/`, `BENCHMARKS.md`, dan `CONTRIBUTING.md` tidak tersedia, serta `gin.go` dan `context.go` hanya sebagian. Karena itu, daftar fitur dan API di atas tidak lengkap dan bagian yang bergantung pada berkas tersebut ditandai.