# mock

Repositori `mock` adalah proyek Go dengan path modul `github.com/golang/mock`. Dari struktur folder, repositori ini berisi dua komponen utama: pustaka `gomock` dan alat baris perintah `mockgen`.

> Catatan: Materi yang diberikan hanya mencakup struktur folder dan `go.mod`. Isi kode sumber tidak disertakan, sehingga deskripsi fungsional di bawah hanya berdasarkan nama file dan folder. Informasi yang tidak dapat dipastikan ditandai secara eksplisit.

## Deskripsi Proyek

Tujuan proyek secara rinci: **Tidak dapat dipastikan dari kode sumber** (isi kode tidak disediakan).

Berdasarkan struktur folder, proyek ini terdiri atas:

- **`gomock`**: paket yang memuat `controller.go`, `call.go`, `callset.go`, dan `matchers.go`. Nama file tersebut mengindikasikan adanya pengendali (controller), pemanggilan (call), kumpulan pemanggilan (callset), dan pencocok (matchers).
- **`mockgen`**: paket yang memuat `mockgen.go`, `parse.go`, `reflect.go`, dan `version.go`, serta subpaket `model`. Nama file tersebut mengindikasikan adanya alat pembangkit kode (generator).

## Fitur Utama

Daftar fitur yang dapat dipastikan dari materi: **Tidak dapat dipastikan dari kode sumber**.

Yang terlihat dari struktur folder:

- Paket `gomock` dengan berkas `controller.go`, `call.go`, `callset.go`, dan `matchers.go`.
- Paket `mockgen` dengan berkas `mockgen.go`, `parse.go`, `reflect.go`, dan `version.go`.
- Subpaket `mockgen/model` yang berisi `model.go`.
- Berkas khusus build Go: `generic_go118.go` dan `generic_notgo118.go`, yang namanya mengindikasikan penanganan berbeda untuk Go 1.18 ke atas dan sebelumnya.
- Skrip CI di folder `ci`: `check_panic_handling.sh` dan `test.sh`.
- Berkas pengujian (`*_test.go`) pada kedua paket, serta `example_test.go` pada `gomock`.

## Prasyarat

- **Go**: `go.mod` menyatakan `go 1.15` sebagai versi Go minimum modul.
- Sistem operasi yang didukung: **Tidak dapat dipastikan dari kode sumber**.

## Instalasi

Perintah instalasi resmi: **Tidak dapat dipastikan dari kode sumber** (tidak ada petunjuk dalam materi).

Yang dapat dipastikan hanyalah path modul:

```
github.com/golang/mock
```

## Cara Penggunaan

Contoh kode dan perintah CLI: **Tidak dapat dipastikan dari kode sumber**. Isi `doc.go`, `example_test.go`, dan `mockgen.go` tidak disertakan, sehingga flag CLI maupun API tidak dapat dituliskan tanpa mengarang.

Untuk contoh penggunaan, lihat berkas `gomock/example_test.go` dan dokumentasi paket di `gomock/doc.go` pada repositori.

## Arsitektur

Struktur folder repositori:

```
├── ci/                  # Skrip CI
│   ├── check_panic_handling.sh
│   └── test.sh
├── gomock/              # Paket gomock
│   ├── internal/
│   │   └── mock_gomock/
│   ├── call.go
│   ├── callset.go
│   ├── controller.go
│   ├── doc.go
│   ├── matchers.go
│   └── *_test.go
├── mockgen/             # Paket mockgen
│   ├── internal/
│   ├── model/
│   │   └── model.go
│   ├── generic_go118.go
│   ├── generic_notgo118.go
│   ├── mockgen.go
│   ├── parse.go
│   ├── reflect.go
│   ├── version.go
│   └── *_test.go
├── AUTHORS
├── CONTRIBUTING.md
├── CONTRIBUTORS
├── go.mod
├── go.sum
└── LICENSE
```

## Metadata Paket

| Properti | Nilai |
|---|---|
| Nama modul | `github.com/golang/mock` |
| Versi Go | `1.15` |
| Versi paket | Tidak dapat dipastikan dari kode sumber |

**Dependensi** (dari `go.mod`):

| Dependensi | Versi |
|---|---|
| `golang.org/x/mod` | `v0.5.1` |
| `golang.org/x/tools` | `v0.1.8` |

## Pengujian

Repositori memiliki skrip `ci/test.sh` dan `ci/check_panic_handling.sh`, serta berkas `*_test.go` di `gomock` dan `mockgen`. Cara menjalankannya secara spesifik: **Tidak dapat dipastikan dari kode sumber**.

## Kontribusi

Repositori memiliki berkas `CONTRIBUTING.md`. Silakan merujuk ke berkas tersebut untuk panduan kontribusi. Isinya tidak disertakan dalam materi, sehingga tidak diringkas di sini.

## Lisensi

Repositori memiliki berkas `LICENSE`, tetapi jenis lisensinya **tidak dapat dipastikan dari kode sumber** karena isi berkas tidak disertakan. Silakan merujuk ke berkas `LICENSE`.

## Penulis dan Kontributor

Repositori memiliki berkas `AUTHORS` dan `CONTRIBUTORS`. Nama-nama di dalamnya **tidak dapat dipastikan dari kode sumber** karena isi berkas tidak disertakan.

## Badges

Tidak ditambahkan, karena tidak ada informasi CI, registri paket, atau lisensi yang dapat dipastikan dari materi untuk menyusun URL badge yang valid.