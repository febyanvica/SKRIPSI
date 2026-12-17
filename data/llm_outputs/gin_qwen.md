# Gin Web Framework

## Deskripsi Proyek
Gin adalah sebuah framework web HTTP yang ditulis dalam bahasa Go (Golang). Framework ini dirancang untuk menyediakan router yang cepat, manajemen konteks yang kaya fitur, serta dukungan luas untuk binding, validasi, dan rendering berbagai format data.

## Prasyarat
- **Go**: Versi 1.25+ (Berdasarkan konfigurasi `debug.go` dan `go.mod` yang mensyaratkan Go 1.26.0).

## Instalasi
Gin didistribusikan sebagai modul Go. Anda dapat menambahkan dan mengimpornya ke dalam proyek Anda menggunakan jalur modul berikut:
```go
import "github.com/gin-gonic/gin"
```
*(Catatan: Perintah CLI spesifik seperti `go get` tidak secara eksplisit tertulis dalam materi sumber, namun merupakan standar ekosistem Go untuk modul dengan jalur `github.com/gin-gonic/gin`).*

## Cara Penggunaan
Berikut adalah contoh dasar penggunaan Gin untuk membuat server HTTP sederhana (diambil dari `doc.go`):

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

## Fitur Utama
- **Routing Cepat**: Menggunakan radix tree yang dioptimalkan untuk pencocokan rute, mendukung parameter (`:param`) dan catch-all (`*catchAll`).
- **Middleware Bawaan**: 
  - `Logger`: Mencatat log request HTTP dengan dukungan warna konsol.
  - `Recovery`: Memulihkan aplikasi dari panic dan mengembalikan status 500.
  - `BasicAuth` & `BasicAuthForProxy`: Middleware otentikasi HTTP dasar.
- **Rendering Respons**: Mendukung JSON, XML, YAML, TOML, Protobuf, BSON, MsgPack, HTML, dan Plain Text.
- **Binding & Validasi**: Mengikat dan memvalidasi data dari JSON, XML, YAML, TOML, Form, Query, URI, Header, Protobuf, dan BSON.
- **Dukungan Protokol Modern**: Dukungan eksperimental untuk HTTP/3 (melalui `quic-go`) dan H2C (HTTP/2 Cleartext).
- **Manajemen Error**: Sistem error terstruktur yang membedakan error publik dan privat.
- **Manajemen Konteks**: Objek `Context` yang komprehensif untuk meneruskan variabel antar-middleware, mengelola alur request, dan merender respons.
- **File Statis**: Penyajian file dan direktori statis dengan opsi untuk menonaktifkan listing direktori (`OnlyFilesFS`).

## Metadata Paket
- **Nama Modul**: `github.com/gin-gonic/gin`
- **Versi**: `v1.12.0`
- **Go Version**: `1.26.0`
- **Dependensi Utama**:
  - `github.com/bytedance/sonic`
  - `github.com/gin-contrib/sse`
  - `github.com/go-playground/validator/v10`
  - `github.com/goccy/go-json`
  - `github.com/goccy/go-yaml`
  - `github.com/json-iterator/go`
  - `github.com/mattn/go-isatty`
  - `github.com/pelletier/go-toml/v2`
  - `github.com/quic-go/quic-go`
  - `go.mongodb.org/mongo-driver/v2`
  - `google.golang.org/protobuf`

## Arsitektur & Struktur Folder
Struktur folder mencerminkan pemisahan tanggung jawab yang jelas dalam framework:
```text
├── binding/        # Logika binding dan validasi request (JSON, XML, Form, dll)
├── codec/json/     # Implementasi codec JSON (sonic, go-json, jsoniter)
├── ginS/           # Wrapper global untuk engine Gin (singleton)
├── internal/       # Paket internal (bytesconv, fs)
├── render/         # Logika rendering respons (JSON, XML, HTML, YAML, dll)
├── testdata/       # Data untuk pengujian (template, sertifikat, proto)
├── gin.go          # Definisi Engine, konfigurasi, dan inisialisasi
├── context.go      # Definisi Context untuk manajemen request & response
├── tree.go         # Implementasi radix tree untuk routing
├── path.go         # Utilitas pembersihan dan manipulasi path URL
├── logger.go       # Middleware Logger
├── recovery.go     # Middleware Recovery (panic recovery)
├── auth.go         # Middleware BasicAuth
├── errors.go       # Definisi tipe dan manajemen error
├── mode.go         # Manajemen mode framework (debug, release, test)
└── utils.go        # Fungsi utilitas umum
```

## Panduan Kontribusi
Proyek ini menyediakan `Makefile` untuk membantu proses pengembangan, pengujian, dan pemeliharaan kode. Perintah yang tersedia:
- `make test`: Menjalankan seluruh pengujian (tests) dan menghasilkan laporan cakupan (coverage).
- `make fmt`: Memformat kode sumber menggunakan `gofmt`.
- `make vet`: Memeriksa konstruk mencurigakan menggunakan `go vet`.
- `make lint`: Memeriksa gaya penulisan kode menggunakan `golint`.
- `make misspell`: Memperbaiki kesalahan ejaan bahasa Inggris dalam kode sumber.
- `make tools`: Menginstal alat bantu seperti `golint` dan `misspell`.

Terdapat juga file `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md` di root repositori yang berisi panduan kontribusi dan tata tertib komunitas.

## Lisensi
Proyek ini dilisensikan di bawah **MIT License**.
Copyright (c) 2014-present Manuel Martínez-Almeida

## Penulis / Kontak
- **Pencipta Utama**: Manuel Martínez-Almeida
- **Tim Inti**: Gin Core Team