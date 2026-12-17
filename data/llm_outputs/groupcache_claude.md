# groupcache

![Go](https://img.shields.io/badge/Go-1.20+-00ADD8?logo=go&logoColor=white)
![License](https://img.shields.io/badge/license-Apache%202.0-blue)

`groupcache` adalah pustaka Go untuk memuat data dengan *caching* dan *de-duplication* yang bekerja lintas sekumpulan proses *peer*. Setiap pemanggilan `Get` pertama-tama memeriksa cache lokal; jika tidak ada, permintaan didelegasikan ke pemilik kanonis (*canonical owner*) dari key tersebut, yang akan memeriksa cache-nya atau akhirnya memuat data dari sumbernya. Pada kasus umum, banyak *cache miss* konkuren untuk key yang sama di seluruh peer hanya menghasilkan satu kali pengisian cache.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Metadata Paket](#metadata-paket)
- [Pengujian](#pengujian)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak / Penulis](#kontak--penulis)

## Fitur Utama

- **Cache terdistribusi antar-peer**: key dipetakan ke peer pemiliknya menggunakan *consistent hashing* (`consistenthash`).
- **Duplicate suppression**: pemanggilan konkuren untuk key yang sama (lokal maupun dari peer lain) hanya menjalankan satu `Get` pada getter; penelepon lain menerima salinan hasilnya (`singleflight`).
- **Dua tingkat cache per `Group`**:
  - `mainCache`: key yang peer ini menjadi pemiliknya.
  - `hotCache`: key milik peer lain yang cukup populer untuk direplikasi lokal, guna menghindari *network hotspotting*.
- **Eviksi LRU** dengan batas ukuran dalam byte (`cacheBytes`) per grup (`lru`).
- **Transport HTTP bawaan** melalui `HTTPPool`, dengan pesan Protocol Buffers (`groupcachepb`).
- **Antarmuka yang dapat diganti**: `Getter`, `Sink`, `PeerPicker`, dan `ProtoGetter` dapat diimplementasikan sendiri.
- **Beberapa jenis `Sink`** untuk menerima hasil: `StringSink`, `ByteViewSink`, `ProtoSink`, `AllocatingByteSliceSink`, dan `TruncatingByteSliceSink`.
- **`ByteView`**: pembungkus *immutable* untuk data byte atau string.
- **Statistik per grup** (`Stats`): `Gets`, `CacheHits`, `PeerLoads`, `PeerErrors`, `Loads`, `LoadsDeduped`, `LocalLoads`, `LocalLoadErrs`, `ServerRequests`; serta `CacheStats` untuk `MainCache` dan `HotCache`.
- **Opsi `HTTPPool`**: `BasePath` (default `/_groupcache/`), `Replicas` (default `50`), dan `HashFn` (default `crc32.ChecksumIEEE`), serta hook `Context` dan `Transport` untuk kustomisasi.

> Catatan dari dokumentasi kode: data yang dikembalikan oleh `Getter` harus *unversioned*, yaitu key harus secara unik mendeskripsikan data yang dimuat, tanpa bergantung pada waktu saat ini atau mekanisme kedaluwarsa cache.

## Prasyarat

- **Go 1.20** atau lebih baru (sesuai direktif `go` pada `go.mod`).
- Sistem operasi: tidak dapat dipastikan dari kode sumber (tidak ada batasan platform yang terlihat).
- Dependensi dikelola melalui Go modules (lihat [Metadata Paket](#metadata-paket)).

## Instalasi

Dari path modul pada `go.mod`:

```bash
go get github.com/golang/groupcache
```

Lalu impor pada kode Anda:

```go
import "github.com/golang/groupcache"
```

## Cara Penggunaan

Contoh berikut diturunkan dari API yang ada di kode sumber (`NewHTTPPool`, `Set`, `NewGroup`, `GetterFunc`, `Get`, dan sink). Alamat peer, nama grup, dan fungsi `loadFromSource` hanyalah ilustrasi.

```go
package main

import (
	"context"
	"log"
	"net/http"

	"github.com/golang/groupcache"
)

func main() {
	// Alamat dasar (base URL) server ini; harus valid dan menunjuk ke proses ini.
	self := "http://10.0.0.1:8000"

	// NewHTTPPool mendaftarkan dirinya sebagai PeerPicker dan sebagai
	// http.Handler pada http.DefaultServeMux. Hanya boleh dipanggil sekali.
	pool := groupcache.NewHTTPPool(self)

	// Tetapkan daftar peer (setiap nilai berupa base URL).
	pool.Set(
		"http://10.0.0.1:8000",
		"http://10.0.0.2:8000",
		"http://10.0.0.3:8000",
	)

	// Buat grup dengan batas cache 64 MiB dan getter untuk memuat data saat cache miss.
	group := groupcache.NewGroup("contoh", 64<<20, groupcache.GetterFunc(
		func(ctx context.Context, key string, dest groupcache.Sink) error {
			data, err := loadFromSource(ctx, key) // fungsi buatan Anda sendiri
			if err != nil {
				return err
			}
			return dest.SetBytes(data)
		}))

	// Layani permintaan dari peer lain.
	go func() {
		log.Fatal(http.ListenAndServe(":8000", nil))
	}()

	// Ambil nilai melalui grup.
	var value []byte
	if err := group.Get(context.Background(), "kunci-1", groupcache.AllocatingByteSliceSink(&value)); err != nil {
		log.Fatal(err)
	}
	log.Printf("panjang nilai: %d", len(value))
}
```

Hal penting terkait perilaku:

- `NewGroup` akan `panic` jika `getter` bernilai `nil` atau nama grup sudah terdaftar.
- `NewHTTPPool` / `NewHTTPPoolOpts` akan `panic` jika dipanggil lebih dari sekali.
- Gunakan `NewHTTPPoolOpts(self, &HTTPPoolOptions{...})` bila ingin mengatur `BasePath`, `Replicas`, atau `HashFn`; fungsi ini tidak mendaftarkan pool ke `http.DefaultServeMux`, sehingga Anda harus mendaftarkannya sendiri dengan `http.Handle`.
- Jika tidak ada `PeerPicker` yang terdaftar, grup bekerja tanpa peer (`NoPeers`).
- Setiap `Getter` harus memanggil tepat satu method `Set*` pada `Sink` saat berhasil.
- Jika `cacheBytes <= 0`, grup tidak menyimpan data pada cache.
- Endpoint antar-peer berbentuk `<BasePath><group>/<key>` dan merespons dengan `Content-Type: application/x-protobuf`.

Tidak ada perintah CLI atau binary yang terlihat pada kode sumber; repositori ini adalah pustaka.

## Arsitektur

```
groupcache/
├── groupcache.go        # Group, Getter, Stats, logika cache (mainCache/hotCache) dan load
├── http.go              # HTTPPool: PeerPicker + http.Handler + klien HTTP antar-peer
├── peers.go             # Antarmuka PeerPicker/ProtoGetter, NoPeers, registrasi peer picker
├── sinks.go             # Antarmuka Sink dan implementasinya
├── byteview.go          # ByteView: tampilan byte immutable
├── consistenthash/      # Implementasi ring hash (consistent hashing)
├── lru/                 # Cache LRU (tidak aman untuk akses konkuren)
├── singleflight/        # Duplicate call suppression
├── groupcachepb/        # Definisi protobuf (GetRequest, GetResponse) dan kode hasil generate
├── testpb/              # Definisi protobuf untuk keperluan pengujian
├── go.mod / go.sum
└── LICENSE
```

Alur singkat `Group.Get(ctx, key, dest)`:

1. Periksa `mainCache`, lalu `hotCache`. Jika ditemukan, hasil langsung dikembalikan.
2. Jika tidak, `load` dijalankan melalui `singleflight` agar hanya satu pemuatan per key berlangsung.
3. `PeerPicker.PickPeer(key)` menentukan apakah peer lain adalah pemilik key. Jika ya, data diambil dari peer tersebut (hasilnya sesekali disalin ke `hotCache`).
4. Jika key dimiliki peer ini, atau pengambilan dari peer gagal, `Getter` dipanggil secara lokal dan hasilnya disimpan di `mainCache`.
5. Jika total ukuran cache melebihi `cacheBytes`, entri terlama dieviksi dari `mainCache` atau `hotCache`.

## Metadata Paket

| Item | Nilai |
| --- | --- |
| Nama modul | `github.com/golang/groupcache` |
| Versi paket | Tidak dapat dipastikan dari kode sumber (tidak ada tag atau berkas versi) |
| Versi Go | `1.20` |
| Dependensi langsung | `github.com/golang/protobuf v1.5.4` |
| Dependensi tidak langsung | `google.golang.org/protobuf v1.33.0` |

## Pengujian

Repositori menyertakan berkas uji (`*_test.go`) pada paket utama, `consistenthash`, `lru`, dan `singleflight`. Dengan toolchain Go standar, pengujian dapat dijalankan dengan:

```bash
go test ./...
```

Benchmark untuk `consistenthash` (`BenchmarkGet8`, `BenchmarkGet32`, `BenchmarkGet128`, `BenchmarkGet512`) dapat dijalankan dengan:

```bash
go test ./consistenthash -bench .
```

## Panduan Kontribusi

Tidak dapat dipastikan dari kode sumber. Tidak ada berkas `CONTRIBUTING` atau petunjuk kontribusi pada materi yang diberikan.

## Lisensi

Didistribusikan di bawah **Apache License, Version 2.0**. Lihat berkas [`LICENSE`](LICENSE). Berkas sumber memuat pemberitahuan hak cipta "Copyright 2012/2013 Google Inc."

## Kontak / Penulis

Tidak ada informasi kontak atau daftar penulis pada metadata. Berkas sumber hanya mencantumkan hak cipta Google Inc. (2012, 2013).