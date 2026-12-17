# protobuf

Repositori Go untuk menangani pesan protocol buffer: marshal/unmarshal wire format, konversi JSON, tipe well-known, dan plugin `protoc-gen-go`.

> **Deprecated:** Gunakan modul `google.golang.org/protobuf` sebagai gantinya. Status deprecation ini tercantum langsung pada `go.mod`, `proto`, `jsonpb`, dan `ptypes` di kode sumber.

## Deskripsi Proyek

`github.com/golang/protobuf` adalah implementasi Go untuk protocol buffer. Berdasarkan kode sumber, repositori ini menyediakan:

- Marshal dan unmarshal antara pesan protobuf dan binary wire format (`proto`).
- Konversi antara pesan protobuf dan JSON sesuai spesifikasi proto3 JSON (`jsonpb`).
- Utilitas untuk tipe well-known seperti `Any`, `Duration`, `Timestamp`, `Struct`, `Empty`, dan `Wrappers` (`ptypes`).
- Plugin compiler `protoc-gen-go` untuk menghasilkan binding Go dari file `.proto`.
- Dukungan ekstensi proto2, buffer encoding/decoding wire format, registry tipe, dan text encoding/decoding.

## Instalasi

Prasyarat yang dapat dipastikan dari kode sumber:

- Go versi 1.17 (dari `go.mod`).
- Dependensi modul:
  - `github.com/google/go-cmp v0.5.5`
  - `google.golang.org/protobuf v1.33.0`

Perintah instalasi tidak tercantum secara eksplisit di kode sumber. Karena ini adalah modul Go, instalasi dapat dilakukan melalui mekanisme modul Go, tetapi perintah spesifiknya tidak dapat dipastikan dari materi yang diberikan.

Untuk membangun plugin `protoc-gen-go`, kode sumber menyatakan agar program dibangun dan ditempatkan dalam `PATH` dengan nama `protoc-gen-go`. Perintah build spesifik tidak tercantum.

## Cara Penggunaan

### Plugin `protoc-gen-go`

Dokumentasi di `protoc-gen-go/main.go` menyatakan plugin dipanggil sebagai:

```sh
protoc --go_out=paths=source_relative:. path/to/file.proto
```

Perintah tersebut menghasilkan binding Go untuk `file.proto` dan menulis output ke:

```text
path/to/file.pb.go
```

Plugin mendukung flag berikut (dari `protoc-gen-go/main.go`):

- `plugins`: daftar plugin yang diaktifkan; nilai yang didukung adalah `grpc`.
- `import_prefix`: prefix yang ditambahkan ke import path.

Contoh mengaktifkan plugin gRPC tidak diberikan secara eksplisit di kode sumber; nilai yang didukung adalah `grpc`.

### Marshal/Unmarshal Wire Format (`proto`)

Fungsi yang tersedia antara lain:

- `proto.Marshal(m Message) ([]byte, error)`
- `proto.Unmarshal(b []byte, m Message) error`
- `proto.UnmarshalMerge(b []byte, m Message) error`
- `proto.Size(m Message) int`
- `proto.Clone(src Message) Message`
- `proto.Merge(dst, src Message)`
- `proto.Equal(x, y Message) bool`
- `proto.DiscardUnknown(m Message)`
- `proto.SetDefaults(m Message)`

Contoh penggunaan tidak diberikan secara lengkap di materi; signature fungsi di atas dapat dijadikan acuan.

### JSON (`jsonpb`)

Paket `jsonpb` menyediakan:

- `Unmarshal(r io.Reader, m proto.Message) error`
- `UnmarshalString(s string, m proto.Message) error`
- `UnmarshalNext(d *json.Decoder, m proto.Message) error`
- `Marshaler.Marshal(w io.Writer, m proto.Message) error`
- `Marshaler.MarshalToString(m proto.Message) (string, error)`

Opsi `Marshaler` yang tercantum di kode sumber: `OrigName`, `EnumsAsInts`, `EmitDefaults`, `Indent`, dan `AnyResolver`. Opsi `Unmarshaler`: `AllowUnknownFields` dan `AnyResolver`.

### Tipe Well-Known (`ptypes`)

Fungsi yang tersedia antara lain:

- `MarshalAny`, `UnmarshalAny`, `AnyMessageName`, `Empty`, `Is`
- `Duration`, `DurationProto`
- `Timestamp`, `TimestampNow`, `TimestampProto`, `TimestampString`

Sebagian besar fungsi tersebut ditandai deprecated dengan alternatif pada paket `google.golang.org/protobuf`.

### Buffer Wire Format (`proto.Buffer`)

`proto.Buffer` menyediakan encoding/decoding primitif wire format, antara lain:

- `EncodeVarint`, `DecodeVarint`
- `EncodeZigzag32`, `DecodeZigzag32`
- `EncodeZigzag64`, `DecodeZigzag64`
- `EncodeFixed32`, `DecodeFixed32`
- `EncodeFixed64`, `DecodeFixed64`
- `EncodeRawBytes`, `DecodeRawBytes`
- `EncodeStringBytes`, `DecodeStringBytes`
- `EncodeMessage`, `DecodeMessage`, `DecodeGroup`
- `SetDeterministic`, `SetBuf`, `Reset`, `Bytes`, `Unread`

## Fitur Utama

- Marshal/unmarshal binary wire format untuk pesan protobuf.
- Dukungan deterministic serialization melalui `Buffer.SetDeterministic`.
- JSON marshaling/unmarshaling sesuai spesifikasi proto3 JSON.
- Dukungan tipe well-known: `Any`, `Duration`, `Timestamp`, `Struct`, `Empty`, `Wrappers`.
- Dukungan ekstensi proto2: `HasExtension`, `GetExtension`, `SetExtension`, `ClearExtension`, `ExtensionDescs`, dan lainnya.
- Registry tipe, enum, file descriptor, dan ekstensi.
- Text encoding/decoding (`proto.TextMarshaler`, `proto.UnmarshalText`).
- Generator kode `protoc-gen-go` dengan opsi plugin `grpc`.
- Alat internal `generate-alias` untuk menghasilkan file alias ke implementasi v2.

## Prasyarat

- Go 1.17 (dari `go.mod`).
- `google.golang.org/protobuf v1.33.0`.
- `github.com/google/go-cmp v0.5.5` (digunakan dalam pengujian).
- Untuk penggunaan plugin: compiler protocol buffer (`protoc`) diperlukan berdasarkan dokumentasi di `protoc-gen-go/main.go`.

## Panduan Kontribusi

Berdasarkan `CONTRIBUTING.md`:

- Proyek menerima kontribusi, tetapi pengembangan utama berfokus pada proyek `protocolbuffers/protobuf-go`; perubahan pada proyek ini terutama untuk perbaikan bug.
- Kontribusi harus disertai Contributor License Agreement (CLA) melalui <https://cla.developers.google.com/>.
- Semua submission memerlukan review melalui GitHub pull requests.

Repositori juga menyediakan skrip:

- `test.bash`: menjalankan `go test ./...`, `go test -tags purego ./...`, `go generate`, pemeriksaan `gofmt`, `git diff`, dan file untracked.
- `regenerate.bash`: menjalankan `go run ./internal/cmd/generate-alias -execute` dan `go test ./protoc-gen-go -regenerate`.

## Lisensi

Lisensi BSD 3-Clause, berdasarkan file `LICENSE`:

- Copyright 2010 The Go Authors.
- Redistribusi source dan binary diperbolehkan dengan mempertahankan copyright notice, daftar kondisi, dan disclaimer.
- Nama Google Inc. maupun kontributor tidak boleh digunakan untuk endorsement tanpa izin tertulis.

## Kontak / Penulis

- `AUTHORS`: source code merujuk pada The Go Authors; daftar utama terdapat di distribusi Go di <http://tip.golang.org/AUTHORS>.
- `CONTRIBUTORS`: source code ditulis oleh kontributor Go; daftar utama terdapat di <http://tip.golang.org/CONTRIBUTORS>.

Informasi kontak langsung tidak tercantum dalam materi.

## Metadata Paket

Dari `go.mod`:

- Module: `github.com/golang/protobuf`
- Go: `1.17`
- Deprecated: Use the `google.golang.org/protobuf` module instead.
- Require:
  - `github.com/google/go-cmp v0.5.5`
  - `google.golang.org/protobuf v1.33.0`

Dari `go.sum`, terdapat entri untuk `golang.org/x/xerrors` dan beberapa versi `google.golang.org/protobuf`, tetapi dependensi langsung yang dinyatakan di `go.mod` hanya dua paket di atas.

## Arsitektur

Struktur folder yang tercantum:

- `descriptor`: file `descriptor.go` dan pengujiannya.
- `internal/cmd/generate-alias`: alat internal untuk menghasilkan alias ke implementasi v2.
- `internal/gengogrpc`: generator konten gRPC (`grpc.go`).
- `internal/testprotos`: proto pengujian (`jsonpb_proto`, `proto2_proto`, `proto3_proto`) dan `regenerate.bash`.
- `jsonpb`: implementasi JSON marshaling/unmarshaling (`decode.go`, `encode.go`, `json.go`).
- `proto`: implementasi inti wire format, buffer, registry, ekstensi, defaults, discard, text encoding/decoding, dan wrappers.
- `protoc-gen-go`: plugin compiler, terdiri dari `main.go`, `descriptor`, `generator`, `grpc`, dan `plugin`.
- `ptypes`: utilitas tipe well-known (`any`, `duration`, `empty`, `struct`, `timestamp`, `wrappers`) beserta file helper dan pengujian.

Repositori juga menyertakan `AUTHORS`, `CONTRIBUTING.md`, `CONTRIBUTORS`, `go.mod`, `go.sum`, `LICENSE`, `regenerate.bash`, dan `test.bash`.

## Badges

Tidak dapat dipastikan dari kode sumber.