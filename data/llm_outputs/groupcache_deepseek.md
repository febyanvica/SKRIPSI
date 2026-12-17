# groupcache

`groupcache` adalah pustaka Go yang menyediakan mekanisme pemuatan data dengan caching dan deduplikasi yang bekerja lintas sekumpulan proses peer.

Setiap `Get` data terlebih dahulu memeriksa cache lokal; jika tidak ditemukan, permintaan didelegasikan ke pemilik kanonik key tersebut (berdasarkan consistent hashing), yang kemudian memeriksa cache-nya sendiri atau akhirnya memuat data. Pada kasus umum, banyak cache miss bersamaan untuk key yang sama di sekumpulan peer menghasilkan hanya satu pengisian cache.

> Deskripsi di atas diambil dari komentar paket pada `groupcache.go`.

## Fitur Utama

Berdasarkan kode sumber yang tersedia, repositori ini menyediakan:

- **Group-aware caching** — `Group` adalah namespace cache dengan data yang dimuat tersebar di satu atau lebih mesin (`groupcache.go`).
- **Deduplikasi pemuatan (singleflight)** — `singleflight.Group` memastikan hanya satu eksekusi yang berjalan untuk suatu key pada satu waktu; pemanggil duplikat menunggu dan menerima hasil yang sama (`singleflight/singleflight.go`).
- **Dua lapis cache per group** — `mainCache` (key yang menjadi otoritas proses ini) dan `hotCache` (key populer yang direplikasi ke proses ini) (`groupcache.go`).
- **Eviction berbasis LRU** — paket `lru` mengimplementasikan cache LRU dengan batas `MaxEntries` dan callback `OnEvicted` (`lru/lru.go`).
- **Consistent hashing** — paket `consistenthash` menyediakan implementasi ring hash dengan jumlah replika dan fungsi hash yang dapat dikonfigurasi (`consistenthash/consistenthash.go`).
- **Peer HTTP** — `HTTPPool` mengimplementasikan `PeerPicker` untuk kumpulan peer HTTP, dengan opsi `BasePath`, `Replicas`, dan `HashFn` (`http.go`).
- **Sink** — antarmuka `Sink` beserta implementasi `StringSink`, `ByteViewSink`, `ProtoSink`, `AllocatingByteSliceSink`, dan `TruncatingByteSliceSink` (`sinks.go`).
- **ByteView** — view byte immutable yang membungkus `[]byte` atau `string` (`byteview.go`).
- **Statistik per group** — struct `Stats` dengan berbagai penghitung seperti `Gets`, `CacheHits`, `PeerLoads`, `PeerErrors`, `Loads`, `LoadsDeduped`, `LocalLoads`, `LocalLoadErrs`, dan `ServerRequests` (`groupcache.go`).
- **Hook registrasi** — `RegisterNewGroupHook`, `RegisterServerStart`, `RegisterPeerPicker`, dan `RegisterPerGroupPeerPicker` (`groupcache.go`, `peers.go`).

## Prasyarat

Dari `go.mod`:

- Go versi **1.20**.
- Dependensi:
  - `github.com/golang/protobuf v1.5.4`
  - `google.golang.org/protobuf v1.33.0` (indirect)

## Instalasi

Modul dideklarasikan sebagai `github.com/golang/groupcache` pada `go.mod`. Perintah instalasi tidak tercantum secara eksplisit dalam kode sumber; namun dengan modul Go, paket dapat diambil menggunakan `go get`:

```
go get github.com/golang/groupcache
```

> Perintah di atas merupakan konsekuensi standar dari metadata `go.mod`; tidak ada perintah instalasi khusus yang didefinisikan di dalam repositori.

## Penggunaan

Contoh di bawah ini disusun hanya dari API yang muncul di kode sumber.

### Membuat group dan melakukan Get

`NewGroup(name string, cacheBytes int64, getter Getter) *Group` membuat group dengan getter. `GetterFunc` mengadaptasi fungsi menjadi `Getter`. `Group.Get` menerima `context.Context`, key, dan `Sink`.

```go
import (
	"context"

	"github.com/golang/groupcache"
)

var g = groupcache.NewGroup("contoh", 1<<20, groupcache.GetterFunc(
	func(ctx context.Context, key string, dest groupcache.Sink) error {
		return dest.SetString("nilai-untuk-" + key)
	},
))

func ambil(ctx context.Context, key string) (string, error) {
	var s string
	err := g.Get(ctx, key, groupcache.StringSink(&s))
	return s, err
}
```

### Sink yang tersedia

Dari `sinks.go`:

- `StringSink(sp *string) Sink`
- `ByteViewSink(dst *ByteView) Sink`
- `ProtoSink(m proto.Message) Sink`
- `AllocatingByteSliceSink(dst *[]byte) Sink`
- `TruncatingByteSliceSink(dst *[]byte) Sink`

### HTTP pool

Dari `http.go`:

- `NewHTTPPool(self string) *HTTPPool` — menginisialisasi pool peer HTTP, mendaftarkan dirinya sebagai `PeerPicker`, dan mendaftarkan dirinya sebagai `http.Handler` pada `http.DefaultServeMux`.
- `NewHTTPPoolOpts(self string, o *HTTPPoolOptions) *HTTPPool` — seperti di atas, tetapi tidak mendaftarkan handler HTTP; pool harus didaftarkan menggunakan `http.Handle`.
- `HTTPPool.Set(peers ...string)` — memperbarui daftar peer.
- `HTTPPoolOptions{BasePath string, Replicas int, HashFn consistenthash.Hash}`.
- Konstanta default: `defaultBasePath = "/_groupcache/"`, `defaultReplicas = 50`.

Catatan dari kode: `NewHTTPPool`/`NewHTTPPoolOpts` memanggil `panic("groupcache: NewHTTPPool must be called only once")` jika dipanggil lebih dari sekali.

### PeerPicker

Dari `peers.go`:

- `type ProtoGetter interface { Get(ctx context.Context, in *pb.GetRequest, out *pb.GetResponse) error }`
- `type PeerPicker interface { PickPeer(key string) (peer ProtoGetter, ok bool) }`
- `NoPeers` — implementasi `PeerPicker` yang tidak pernah menemukan peer.
- `RegisterPeerPicker(fn func() PeerPicker)` dan `RegisterPerGroupPeerPicker(fn func(groupName string) PeerPicker)` — masing-masing harus dipanggil tepat satu kali, tidak keduanya.

### Statistik cache

Dari `groupcache.go`:

- `Group.CacheStats(which CacheType) CacheStats` dengan `CacheType` berupa `MainCache` atau `HotCache`.

### Paket `lru`

Dari `lru/lru.go`:

- `New(maxEntries int) *Cache`
- `Cache.Add(key Key, value interface{})`
- `Cache.Get(key Key) (value interface{}, ok bool)`
- `Cache.Remove(key Key)`
- `Cache.RemoveOldest()`
- `Cache.Len() int`
- `Cache.Clear()`
- Field `MaxEntries int` dan `OnEvicted func(key Key, value interface{})`.

Catatan: `Cache` tidak aman untuk akses konkuren.

### Paket `consistenthash`

Dari `consistenthash/consistenthash.go`:

- `New(replicas int, fn Hash) *Map`
- `Map.Add(keys ...string)`
- `Map.Get(key string) string`
- `Map.IsEmpty() bool`
- `type Hash func(data []byte) uint32`; jika `nil`, default menggunakan `crc32.ChecksumIEEE`.

### Paket `singleflight`

Dari `singleflight/singleflight.go`:

- `Group.Do(key string, fn func() (interface{}, error)) (interface{}, error)` — memastikan hanya satu eksekusi berjalan untuk key tertentu; pemanggil duplikat menunggu dan menerima hasil yang sama.

## Struktur Repositori

```
├── consistenthash/     # implementasi ring hash
├── groupcachepb/       # definisi protobuf untuk permintaan/respons Get
├── lru/                # cache LRU
├── singleflight/       # mekanisme penekanan pemanggilan duplikat
├── testpb/             # protobuf untuk pengujian
├── byteview.go         # view byte immutable
├── groupcache.go       # paket utama: Getter, Group, cache, statistik
├── http.go             # HTTPPool dan httpGetter
├── peers.go            # antarmuka PeerPicker/ProtoGetter dan registrasi
├── sinks.go            # antarmuka Sink dan implementasinya
├── go.mod
├── go.sum
└── LICENSE
```

## Pengujian

Repositori menyertakan berkas pengujian (`*_test.go`) untuk paket utama, `byteview`, `http`, `lru`, `singleflight`, dan `consistenthash`. Perintah pengujian tidak tercantum secara eksplisit dalam kode sumber; dengan konvensi Go, pengujian dapat dijalankan menggunakan `go test ./...`.

> Perintah di atas merupakan konvensi standar ekosistem Go, bukan perintah yang didefinisikan di dalam repositori.

## Metadata Paket

- **Nama modul:** `github.com/golang/groupcache`
- **Versi Go:** 1.20
- **Dependensi langsung:** `github.com/golang/protobuf v1.5.4`
- **Dependensi tidak langsung:** `google.golang.org/protobuf v1.33.0`
- **Versi paket:** Tidak dapat dipastikan dari kode sumber (tidak ada tag versi yang tercantum).

## Kontribusi

Tidak ada panduan kontribusi (misalnya `CONTRIBUTING.md` atau instruksi di dalam kode) yang ditemukan dalam materi yang diberikan. Tidak dapat dipastikan dari kode sumber.

## Lisensi

Repositori menyertakan berkas `LICENSE` berisi **Apache License, Version 2.0** (Januari 2004, http://www.apache.org/licenses/). Header lisensi Apache 2.0 juga muncul di bagian atas berkas-berkas sumber.

## Kontak / Penulis

Header hak cipta pada berkas sumber mencantumkan "Copyright 2012 Google Inc." dan "Copyright 2013 Google Inc.". Tidak ada informasi kontak atau daftar penulis terpisah yang ditemukan dalam materi yang diberikan.

## Badges

Tidak ada informasi badge (misalnya status CI, cakupan, atau versi) yang ditemukan dalam materi yang diberikan. Tidak dapat dipastikan dari kode sumber.