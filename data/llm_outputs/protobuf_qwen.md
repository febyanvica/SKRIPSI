# Go Protocol Buffers

> **Catatan Depreksi:** Modul ini (`github.com/golang/protobuf`) telah didepresiasi. Silakan gunakan modul `"google.golang.org/protobuf"` sebagai gantinya. Paket-paket di dalam repositori ini (seperti `proto`, `jsonpb`, dan `ptypes`) kini berfungsi sebagai lapisan kompatibilitas yang membungkus API v2.

## Deskripsi Proyek
Repositori ini menyediakan dukungan Go untuk Google Protocol Buffers. Proyek ini merupakan versi API v1 dari Go protobufs yang menyediakan fungsionalitas untuk menangani pesan protocol buffer, termasuk marshaling dan unmarshaling antara pesan protobuf dengan format wire biner, JSON, dan teks.

## Metadata Paket
* **Nama Modul:** `github.com/golang/protobuf`
* **Versi Go:** `1.17`
* **Dependensi:**
  * `github.com/google/go-cmp v0.5.5`
  * `google.golang.org/protobuf v1.33.0`

## Prasyarat
* Go versi 1.17 atau yang lebih baru.
* Compiler Protocol Buffers (`protoc`) untuk menghasilkan kode dari file `.proto`.

## Instalasi
Untuk menggunakan pustaka ini sebagai dependensi dalam proyek Go Anda:
```bash
go get github.com/golang/protobuf
```

Untuk menginstal *plugin* generator kode (`protoc-gen-go`), bangun program ini dan pastikan dapat diakses di dalam `PATH` sistem Anda dengan nama `protoc-gen-go`.

## Cara Penggunaan

### Generator Kode (CLI)
Gunakan `protoc` dengan plugin `protoc-gen-go` untuk menghasilkan binding Go dari file `.proto`:
```bash
protoc --go_out=paths=source_relative:. path/to/file.proto
```
Perintah di atas akan menghasilkan file `path/to/file.pb.go`.

Plugin ini juga mendukung pembuatan kode gRPC jika diaktifkan melalui flag `plugins`:
```bash
protoc --go_out=plugins=grpc,paths=source_relative:. path/to/file.proto
```

### Marshal dan Unmarshal (Konsep API)
* **Format Biner:** Gunakan paket `proto` (contoh: `proto.Marshal`, `proto.Unmarshal`, `proto.Buffer`).
* **Format JSON:** Gunakan paket `jsonpb` (contoh: `jsonpb.Marshaler{}.Marshal`, `jsonpb.Unmarshaler{}.Unmarshal`).
* **Format Teks:** Gunakan `proto.TextMarshaler` dan `proto.UnmarshalText`.
* **Well-Known Types:** Gunakan paket `ptypes` untuk berinteraksi dengan tipe seperti `Any`, `Duration`, dan `Timestamp`.

*(Catatan: Sesuai dengan pesan depreksi di dalam kode sumber, sangat disarankan untuk bermigrasi ke API v2 `google.golang.org/protobuf` dan menggunakan metode bawaan seperti `protojson` atau metode pada tipe well-known langsung).*

## Fitur Utama
* **Marshaling/Unmarshaling Biner:** Konversi antara pesan protobuf dan format wire biner.
* **Marshaling/Unmarshaling JSON:** Konversi antara pesan protobuf dan representasi JSON (mengikuti spesifikasi proto3).
* **Format Teks:** Dukungan untuk marshaling dan unmarshaling format teks protobuf.
* **Well-Known Types:** Dukungan untuk tipe bawaan seperti `Any`, `Duration`, `Timestamp`, `Struct`, `Empty`, dan `Wrappers`.
* **Generator Kode:** Plugin `protoc-gen-go` untuk compiler `protoc`.
* **Ekstensi & Registry:** Dukungan untuk ekstensi proto2, registrasi tipe pesan, enum, dan file descriptor.
* **Buffer yang Dapat Digunakan Kembali:** Tipe `proto.Buffer` untuk mengurangi penggunaan memori saat encoding/decoding.

## Arsitektur & Struktur Folder
* `proto/`: API inti untuk manipulasi pesan, registry, properti, dan utilitas format teks/biner.
* `jsonpb/`: Fungsionalitas untuk marshal dan unmarshal JSON.
* `ptypes/`: Paket untuk *well-known types* (`any`, `duration`, `timestamp`, `struct`, `wrappers`, `empty`).
* `protoc-gen-go/`: Kode sumber untuk plugin generator `protoc`.
* `descriptor/`: Utilitas terkait descriptor protobuf.
* `internal/`: Kode internal, alat bantu (`cmd/generate-alias`), generator gRPC (`gengogrpc`), dan prototipe pengujian (`testprotos`).

## Panduan Kontribusi
Proyek ini adalah open source dan menerima kontribusi. Namun, sebagian besar upaya pengembangan baru difokuskan pada repositori [protocolbuffers/protobuf-go](https://github.com/protocolbuffers/protobuf-go), dan perubahan pada repositori ini terutama dicadangkan untuk perbaikan *bug*.

* **CLA:** Kontribusi harus disertai dengan *Contributor License Agreement*. Anda dapat meninjau atau menandatangani CLA di https://cla.developers.google.com/.
* **Code Reviews:** Semua submisi memerlukan tinjauan melalui *GitHub pull requests*.
* **Pengujian Lokal:** Anda dapat menjalankan skrip pengujian menyeluruh (termasuk `go test`, `go generate`, `gofmt`, dan pengecekan `git diff`) menggunakan:
  ```bash
  ./test.bash
  ```
* **Regenerasi Kode:** Untuk menghasilkan ulang file alias dan prototipe pengujian, gunakan:
  ```bash
  ./regenerate.bash
  ```

## Lisensi
Didistribusikan di bawah **BSD-style License**.
Copyright 2010 The Go Authors. All rights reserved.

## Kontak / Penulis
* **Penulis:** The Go Authors
* **Kontributor:** Komunitas Kontributor Go
*(Daftar master penulis dan kontributor dapat ditemukan di distribusi utama Go).*

## Badges
Tidak dapat dipastikan dari kode sumber.