# groupcache

## Deskripsi
`groupcache` adalah sebuah paket Go yang menyediakan mekanisme pemuatan data dengan caching dan de-duplication yang bekerja di seluruh sekumpulan proses peer. 

Setiap permintaan `Get` data pertama-tama akan mencari di cache lokal. Jika tidak ditemukan, permintaan akan didelegasikan ke pemilik canonical dari key tersebut (berdasarkan consistent hashing), yang kemudian akan memeriksa cache-nya atau akhirnya memuat data tersebut. Dalam kasus umum, banyak cache miss yang terjadi secara konkuren di seluruh sekumpulan peer untuk key yang sama hanya akan menghasilkan satu pengisian cache (cache fill).

## Fitur Utama
- **Distributed Caching**: Bekerja lintas sekumpulan proses peer.
- **De-duplication (Singleflight)**: Mencegah *cache stampede* dengan memastikan hanya satu eksekusi yang berjalan untuk key tertentu pada satu waktu.
- **Consistent Hashing**: Mendistribusikan key ke peer secara merata menggunakan *ring hash*.
- **LRU Cache**: Menggunakan *Least Recently Used* (LRU) untuk manajemen cache lokal.
- **HTTP Peer Pool**: Komunikasi antar peer dilakukan melalui HTTP menggunakan Protocol Buffers.
- **Flexible Sinks**: Mendukung berbagai jenis sink untuk menerima data (`StringSink`, `ByteViewSink`, `ProtoSink`, `AllocatingByteSliceSink`, `TruncatingByteSliceSink`).

## Prasyarat
- Go versi 1.20 atau lebih baru.

## Metadata Paket
- **Modul**: `github.com/golang/groupcache`
- **Versi Go**: `1.20`
- **Dependensi**:
  - `github.com/golang/protobuf v1.5.4`
  - `google.golang.org/protobuf v1.33.0` (indirect)

## Arsitektur dan Struktur Folder
```text
├── consistenthash/   # Implementasi ring hash untuk distribusi key ke peer
├── groupcachepb/     # Definisi Protocol Buffers untuk komunikasi antar peer
├── lru/              # Implementasi LRU cache untuk penyimpanan lokal
├── singleflight/     # Mekanisme duplicate function call suppression
├── testpb/           # Protobuf dan utilitas untuk pengujian
├── byteview.go       # Tipe data ByteView untuk representasi byte yang immutable
├── groupcache.go     # Logika utama grup, cache, dan singleflight
├── http.go           # Implementasi HTTPPool untuk komunikasi antar peer
├── peers.go          # Interface dan registrasi untuk PeerPicker
└── sinks.go          # Implementasi berbagai tipe Sink untuk menerima data
```

## Instalasi
Untuk menginstal paket ini, gunakan perintah `go get`:
```bash
go get github.com/golang/groupcache
```

## Cara Penggunaan

### 1. Inisialisasi HTTP Pool
Setiap node dalam kluster perlu menginisialisasi `HTTPPool` dan mendaftarkan URL peer lainnya.

```go
import "github.com/golang/groupcache"

// URL dasar dari server ini, misal "http://10.0.0.1:8000"
selfURL := "http://10.0.0.1:8000"
pool := groupcache.NewHTTPPool(selfURL)

// Mendaftarkan URL peer lainnya
pool.Set(
    "http://10.0.0.1:8000",
    "http://10.0.0.2:8000",
    "http://10.0.0.3:8000",
)
```
*(Catatan: `NewHTTPPool` secara otomatis mendaftarkan dirinya ke `http.DefaultServeMux` dengan path default `/_groupcache/`)*

### 2. Membuat Group dan Getter
Buat sebuah `Group` dengan nama yang unik, batas ukuran cache (dalam byte), dan sebuah `Getter` yang berisi logika untuk memuat data jika tidak ada di cache.

```go
import (
    "context"
    "github.com/golang/groupcache"
)

// Membuat grup baru dengan batas cache 64MB
var myGroup = groupcache.NewGroup("my_group", 64<<20, groupcache.GetterFunc(
    func(ctx context.Context, key string, dest groupcache.Sink) error {
        // Logika untuk memuat data dari database atau sumber asli
        data, err := loadFromDatabase(key)
        if err != nil {
            return err
        }
        
        // Set data ke sink (contoh menggunakan byte slice)
        dest.SetBytes(data)
        return nil
    },
))
```

### 3. Mengambil Data
Gunakan metode `Get` untuk mengambil data. Anda dapat menggunakan berbagai jenis `Sink` untuk menerima hasilnya.

**Menggunakan `AllocatingByteSliceSink`:**
```go
var data []byte
err := myGroup.Get(ctx, "my_key", groupcache.AllocatingByteSliceSink(&data))
if err != nil {
    // tangani error
}
```

**Menggunakan `StringSink`:**
```go
var stringValue string
err := myGroup.Get(ctx, "my_key", groupcache.StringSink(&stringValue))
```

**Menggunakan `ProtoSink`:**
```go
import "github.com/golang/groupcache/testpb" // atau proto buatan Anda sendiri

msg := &testpb.TestMessage{}
err := myGroup.Get(ctx, "my_key", groupcache.ProtoSink(msg))
```

### 4. Menjalankan Server HTTP
Pastikan server HTTP berjalan untuk melayani permintaan dari peer lain.

```go
import "net/http"

// pool sudah terdaftar di DefaultServeMux jika menggunakan NewHTTPPool
http.ListenAndServe(":8000", nil)
```

## Panduan Kontribusi
Tidak dapat dipastikan dari kode sumber.

## Badges
Tidak dapat dipastikan dari kode sumber.

## Kontak / Penulis
Google Inc. (Berdasarkan notasi hak cipta dalam kode sumber).

## Lisensi
Proyek ini dilisensikan di bawah **Apache License 2.0**. 
Hak Cipta © 2012, 2013 Google Inc.