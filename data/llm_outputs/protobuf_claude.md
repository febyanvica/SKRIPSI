# protobuf (`github.com/golang/protobuf`)

Implementasi Go untuk Protocol Buffers generasi pertama (API v1) yang sekarang berfungsi sebagai lapisan kompatibilitas di atas modul `google.golang.org/protobuf`.

> **Status: Deprecated.** `go.mod` menandai modul ini sebagai deprecated dengan pesan: *Use the "google.golang.org/protobuf" module instead.* Menurut `CONTRIBUTING.md`, proyek ini adalah versi mayor pertama Go protobuf, sedangkan revisi mayor berikutnya berada di [protocolbuffers/protobuf-go](https://github.com/protocolbuffers/protobuf-go). Sebagian besar pengembangan baru difokuskan di sana, dan perubahan di repositori ini terutama dicadangkan untuk perbaikan bug.

## Daftar Isi

- [Gambaran Umum](#gambaran-umum)
- [Struktur Repositori](#struktur-repositori)
- [Persyaratan dan Dependensi](#persyaratan-dan-dependensi)
- [protoc-gen-go](#protoc-gen-go)
- [Ringkasan Paket](#ringkasan-paket)
- [Contoh Penggunaan](#contoh-penggunaan)
- [Pengujian dan Regenerasi Kode](#pengujian-dan-regenerasi-kode)
- [Berkontribusi](#berkontribusi)
- [Lisensi](#lisensi)

## Gambaran Umum

Dari kode sumber yang ada, repositori ini menyediakan:

- Paket `proto` untuk marshal/unmarshal pesan ke format *wire* biner, serta operasi seperti `Clone`, `Merge`, `Equal`, `DiscardUnknown`, dan `SetDefaults`.
- Paket `jsonpb` untuk konversi antara pesan protobuf dan JSON.
- Paket `ptypes` beserta sub-paket tipe *well-known* (`any`, `duration`, `empty`, `struct`, `timestamp`, `wrappers`).
- Plugin kompiler `protoc-gen-go` untuk menghasilkan kode Go dari file `.proto`.

Banyak fungsi di paket ini berfungsi sebagai pembungkus yang meneruskan pekerjaan ke `google.golang.org/protobuf` (misalnya `proto.Marshal` memanggil `MarshalOptions` dari modul v2). Sebagian besar API ditandai `Deprecated` dengan petunjuk alternatif yang disarankan di komentar kodenya.

## Struktur Repositori

```
├── descriptor            # descriptor.go, descriptor_test.go
├── internal
│   ├── cmd/generate-alias   # generator file alias (lihat bagian regenerasi)
│   ├── gengogrpc            # grpc.go, dipakai protoc-gen-go untuk plugin grpc
│   └── testprotos           # jsonpb_proto, proto2_proto, proto3_proto, regenerate.bash
├── jsonpb                # decode.go, encode.go, json.go, json_test.go
├── proto                 # buffer, defaults, deprecated, discard, extensions,
│                         # properties, proto, registry, text_*, wire, wrappers + test
├── protoc-gen-go         # main.go, descriptor, generator, grpc, plugin
├── ptypes                # any, duration, empty, struct, timestamp, wrappers + helper
├── AUTHORS
├── CONTRIBUTING.md
├── CONTRIBUTORS
├── LICENSE
├── go.mod
├── go.sum
├── regenerate.bash
└── test.bash
```

## Persyaratan dan Dependensi

Dari `go.mod`:

- Path modul: `github.com/golang/protobuf`
- Versi Go: `go 1.17`
- Dependensi langsung:
  - `google.golang.org/protobuf` v1.33.0
  - `github.com/google/go-cmp` v0.5.5

## protoc-gen-go

`protoc-gen-go` adalah plugin untuk *protocol buffer compiler* (`protoc`) yang menghasilkan kode Go. Menurut komentar di `protoc-gen-go/main.go`, plugin ini dipasang dengan membangun program tersebut dan menaruhnya di `PATH` dengan nama `protoc-gen-go`. Sufiks `go` menjadi bagian dari argumen `protoc`, sehingga dipanggil seperti berikut:

```sh
protoc --go_out=paths=source_relative:. path/to/file.proto
```

Dengan masukan tersebut, keluaran ditulis ke `path/to/file.pb.go`.

Flag yang dikenali di `main.go`:

| Flag | Keterangan |
| --- | --- |
| `plugins` | Daftar plugin yang diaktifkan, dipisah koma. Nilai yang didukung: `grpc`. Nilai lain menghasilkan galat `unknown plugin`. |
| `import_prefix` | Awalan yang ditambahkan ke path impor (kecuali `context`, `fmt`, dan `math`). |

Perintah instalasi spesifik (misalnya `go install`) tidak muncul dalam materi yang diberikan: Tidak dapat dipastikan dari kode sumber.

## Ringkasan Paket

### `proto`

Menurut dokumentasi paketnya, paket ini menangani pesan protocol buffer, terutama marshal dan unmarshal antara pesan dan format *wire* biner. Paket ini ditandai *Deprecated* demi `google.golang.org/protobuf/proto`.

Fungsi dan tipe utama yang terlihat di kode:

| Kategori | API |
| --- | --- |
| Encode/decode | `Marshal`, `Unmarshal`, `UnmarshalMerge`, `Size` |
| Operasi pesan | `Clone`, `Merge`, `Equal` |
| Konversi v1/v2 | `MessageV1`, `MessageV2`, `MessageReflect` |
| Unknown field dan default | `DiscardUnknown`, `SetDefaults` |
| Buffer biner | `Buffer` (`NewBuffer`, `Marshal`, `Unmarshal`, `EncodeVarint`, `DecodeVarint`, `EncodeMessage`, `DecodeMessage`, dan lainnya), `EncodeVarint`, `DecodeVarint`, `SizeVarint` |
| Konstanta wire | `WireVarint`, `WireFixed32`, `WireFixed64`, `WireBytes`, `WireStartGroup`, `WireEndGroup` |
| Ekstensi | `ExtensionDesc`, `HasExtension`, `GetExtension`, `GetExtensions`, `SetExtension`, `ClearExtension`, `ClearAllExtensions`, `ExtensionDescs`, `ErrMissingExtension` |
| Registry (deprecated) | `RegisterFile`, `FileDescriptor`, `RegisterEnum`, `EnumValueMap`, `RegisterType`, `MessageType`, `MessageName`, `RegisterExtension`, `RegisteredExtensions` |
| Helper pointer | `Bool`, `Int32`, `Int64`, `Uint32`, `Uint64`, `Float32`, `Float64`, `String` |
| Galat | `RequiredNotSetError`, `ErrNil` |

Catatan perilaku dari komentar kode:

- `Unmarshal` mereset pesan sebelum mengurai; gunakan `UnmarshalMerge` untuk mempertahankan dan menambahkan data yang ada.
- `Marshal` dan `Unmarshal` mengembalikan `RequiredNotSetError` bila ada field `required` yang belum terisi.
- `SetDefaults` mengisi field skalar yang belum terisi dengan nilai default, kecuali field di dalam `oneof`, dan berjalan rekursif pada field pesan yang terisi.

Interface `Marshaler`, `Unmarshaler`, dan `Merger` ditandai *Deprecated: Do not implement*. Berkas `deprecated.go`, `properties.go`, dan sebagian besar API registry juga ditandai deprecated.

File `text_encode.go` dan `text_decode.go` ada di struktur folder tetapi isinya tidak disertakan dalam materi. Dari file uji terlihat pemakaian `proto.CompactTextString`, `proto.UnmarshalText`, dan `proto.TextMarshaler`, namun detail API format teks: Tidak dapat dipastikan dari kode sumber.

### `jsonpb`

Konversi antara pesan protobuf dan JSON, mengikuti spesifikasi [proto3 JSON](https://developers.google.com/protocol-buffers/docs/proto3#json). Dokumentasinya memperingatkan agar tidak mengandalkan perilaku bawaan `encoding/json` pada tipe pesan hasil generate. Paket ini ditandai *Deprecated* demi `google.golang.org/protobuf/encoding/protojson`.

**Encode** (`Marshaler`):

| Field | Fungsi |
| --- | --- |
| `OrigName` | Memakai nama field protobuf asli |
| `EnumsAsInts` | Menulis enum sebagai integer, bukan string |
| `EmitDefaults` | Menulis field bernilai nol |
| `Indent` | Kosong berarti JSON ringkas; selain itu setiap entri ditulis di baris sendiri |
| `AnyResolver` | Resolver untuk `google.protobuf.Any`; bila kosong dipakai registry global |

Method: `Marshal(w io.Writer, m)` dan `MarshalToString(m)`.

**Decode**:

- `Unmarshal(r io.Reader, m)`, `UnmarshalString(s, m)`, `UnmarshalNext(d *json.Decoder, m)`
- `Unmarshaler` dengan opsi `AllowUnknownFields` dan `AnyResolver`.

Interface `AnyResolver` memiliki method `Resolve(typeURL string) (proto.Message, error)`. Interface `JSONPBMarshaler` dan `JSONPBUnmarshaler` untuk kustomisasi JSON ditandai *Deprecated*.

### `ptypes`

Dokumentasi paket menyatakan fungsionalitas tipe *well-known* sekarang disuntikkan langsung ke paket hasil generate, dan paket `ptypes` ditandai *Deprecated*. Pemetaan alternatif yang tertulis di komentar kode:

| Fungsi `ptypes` | Alternatif yang disarankan |
| --- | --- |
| `MarshalAny` | `anypb.New` |
| `UnmarshalAny` | method `any.UnmarshalTo` |
| `Is` | method `any.MessageIs` |
| `Empty` | `protoregistry.GlobalTypes.FindMessageByName` |
| `AnyMessageName` | method `any.MessageName` |
| `Duration` | `dur.AsDuration` dan `dur.CheckValid` |
| `DurationProto` | `durationpb.New` |
| `Timestamp` | `ts.AsTime` dan `ts.CheckValid` |
| `TimestampNow` | `timestamppb.Now` |
| `TimestampProto` | `timestamppb.New` |

Tipe `DynamicAny` memungkinkan `UnmarshalAny` mengalokasikan pesan secara otomatis berdasarkan tipe pada pesan `Any`. Awalan URL tipe yang dipakai `MarshalAny` adalah `type.googleapis.com/`.

Sub-paket `ptypes/any`, `duration`, `empty`, `struct`, `timestamp`, dan `wrappers` berisi file `*.pb.go`. Menurut `internal/cmd/generate-alias`, paket-paket ini diteruskan (*forward*) ke paket v2 di `google.golang.org/protobuf/types/known/...` (serta `descriptorpb` dan `pluginpb` untuk `protoc-gen-go/descriptor` dan `protoc-gen-go/plugin`).

### `descriptor`, `protoc-gen-go/descriptor`, `protoc-gen-go/plugin`

Isi `descriptor/descriptor.go` tidak disertakan dalam materi: Tidak dapat dipastikan dari kode sumber. Dua paket terakhir adalah file `*.pb.go` yang dibuat oleh `generate-alias` sebagai alias ke `descriptorpb` dan `pluginpb`.

### `internal`

Paket internal (`internal/cmd/generate-alias`, `internal/gengogrpc`, `internal/testprotos`) dipakai untuk pembuatan kode dan pengujian, bukan untuk dipakai langsung oleh pengguna.

## Contoh Penggunaan

Contoh berikut hanya memakai API yang terlihat di kode sumber. `m` adalah pesan hasil generate `protoc-gen-go` milik Anda sendiri.

```go
import (
	"github.com/golang/protobuf/jsonpb"
	"github.com/golang/protobuf/proto"
)

// Wire format biner
b, err := proto.Marshal(m)
if err != nil {
	// tangani galat
}
err = proto.Unmarshal(b, m)

// JSON
marshaler := jsonpb.Marshaler{OrigName: true, Indent: "  "}
s, err := marshaler.MarshalToString(m)

err = jsonpb.UnmarshalString(s, m)
```

Untuk proyek baru, kode sumber sendiri mengarahkan ke `google.golang.org/protobuf` (`proto` dan `protojson`).

## Pengujian dan Regenerasi Kode

Skrip `test.bash` (dijalankan dari root repositori git) menjalankan langkah berikut dan keluar dengan status 1 bila ada yang menghasilkan keluaran atau perbedaan:

1. `go test ./...`
2. `go test -tags purego ./...`
3. `go run ./internal/cmd/generate-alias` (memeriksa file alias masih sinkron)
4. `gofmt -d` pada semua file `.go` yang dilacak git
5. `git diff` dan `git ls-files --others --exclude-standard` (memastikan tidak ada perubahan atau file tak terlacak)

Menjalankan skrip:

```sh
./test.bash
```

Untuk meregenerasi kode, `regenerate.bash` menjalankan:

```sh
go run ./internal/cmd/generate-alias -execute
go test ./protoc-gen-go -regenerate
```

`internal/cmd/generate-alias` membuat file `.pb.go` yang meneruskan paket lama ke paket v2. Tanpa flag `-execute` program hanya menampilkan `diff` terhadap file yang ada. Direktif `//go:generate go run . -execute` tercantum di kode tersebut.

Skrip `internal/testprotos/regenerate.bash` ada di struktur folder, tetapi isinya tidak disertakan: Tidak dapat dipastikan dari kode sumber.

## Berkontribusi

Berdasarkan `CONTRIBUTING.md`:

- Kontribusi harus disertai *Contributor License Agreement* (CLA) dari <https://cla.developers.google.com/>.
- Semua kiriman, termasuk dari anggota proyek, memerlukan *code review* melalui pull request GitHub.
- Pengembangan baru difokuskan di [protocolbuffers/protobuf-go](https://github.com/protocolbuffers/protobuf-go); perubahan di repositori ini terutama untuk perbaikan bug.

## Lisensi

Berlisensi gaya BSD. Hak cipta 2010 The Go Authors. Lihat berkas [LICENSE](LICENSE) untuk teks lengkap. Daftar penulis dan kontributor merujuk ke distribusi utama Go (lihat [AUTHORS](AUTHORS) dan [CONTRIBUTORS](CONTRIBUTORS)).