# frp

**frp** adalah fast reverse proxy yang memungkinkan Anda mengekspos layanan lokal yang berada di belakang NAT atau firewall ke internet. Proyek ini terdiri dari server (`frps`) dan client (`frpc`).

## Fitur Utama

* **Berbagai Jenis Proxy**: Mendukung TCP, UDP, HTTP, HTTPS, TCPMux, STCP, SUDP, dan XTCP.
* **NAT Hole Punching**: Koneksi peer-to-peer melalui NAT menggunakan `xtcp` dan `sudp`.
* **Transport Multiplexing**: Dukungan untuk TCP, KCP, QUIC, WebSocket, dan TLS.
* **SSH Tunnel Gateway**: Menginisialisasi client proxy melalui koneksi SSH.
* **Virtual Network (TUN)**: Dukungan untuk perangkat TUN (`vnet`) menggunakan WireGuard.
* **Autentikasi**: Mendukung Token dan OIDC (OpenID Connect).
* **Web Dashboard**: UI berbasis Vue 3 untuk memantau dan mengelola `frpc` dan `frps`.
* **Metrics & Monitoring**: Dukungan Prometheus dan server metrik terpisah (`metricsServer`) untuk health check dan profiling.
* **Hot Reload**: Memuat ulang konfigurasi dan menyegarkan file sertifikat pada `frpc` tanpa memutus koneksi yang ada (`frpc reload`).
* **Plugin Server**: Dukungan untuk plugin HTTP pada sisi server.

## Prasyarat

* **Go**: versi 1.26.0 atau lebih baru (untuk membangun dari sumber).
* **Node.js & npm**: Diperlukan untuk membangun aset web dashboard.
* **Sistem Operasi & Arsitektur yang Didukung**:
  * OS: Linux, Windows, Darwin, FreeBSD, OpenBSD, Android.
  * Arch: 386, amd64, arm, arm64, mips64, mips64le, mips, mipsle, riscv64, loong64.

## Instalasi

### Membangun dari Sumber (Build from Source)

```bash
# Kloning repositori
git clone https://github.com/fatedier/frp.git
cd frp

# Membangun binary frps dan frpc
make build

# Atau bangun secara terpisah
make frps
make frpc

# Membangun web dashboard
make web

# Membangun semua (formatting, web, build)
make all
```

### Script Download & Package

```bash
# Download versi rilis terbaru
./hack/download.sh

# Package binary untuk berbagai OS/Arch
./package.sh
```

## Cara Penggunaan

### Konfigurasi Server (`frps`)

Buat file `frps.toml`:
```toml
bindPort = 7000
```

Jalankan server:
```bash
./frps -c frps.toml
```

### Konfigurasi Client (`frpc`)

Buat file `frpc.toml`:
```toml
serverAddr = "127.0.0.1"
serverPort = 7000

[[proxies]]
name = "test-tcp"
type = "tcp"
localIP = "127.0.0.1"
localPort = 22
remotePort = 6000
```

Jalankan client:
```bash
./frpc -c frpc.toml
```

### Perintah CLI

* `frps -c <config_file>`: Menjalankan server dengan file konfigurasi (format TOML/YAML/JSON).
* `frpc -c <config_file>`: Menjalankan client dengan file konfigurasi.
* `frps -v` / `frpc -v`: Menampilkan versi.
* `frpc reload`: Memuat ulang konfigurasi client tanpa restart.

## Arsitektur Proyek

* `cmd/`: Entry point untuk binary `frpc` dan `frps`.
* `client/`: Logika sisi client, manajemen proxy, visitor, dan koneksi kontrol.
* `server/`: Logika sisi server, manajemen kontrol, registry client, proxy, dan port.
* `pkg/`: Paket bersama (auth, config, msg, nathole, vnet, transport, util, ssh, dll).
* `web/`: Frontend dashboard untuk `frpc` dan `frps` (Vue 3 workspaces).
* `conf/`: Contoh file konfigurasi (TOML).
* `assets/`: File statis web yang di-embed ke dalam binary.

## Metadata Paket

* **Module**: `github.com/fatedier/frp`
* **Go Version**: `1.26.0`
* **Dependensi Utama (Go)**:
  * `github.com/spf13/cobra` (CLI)
  * `github.com/quic-go/quic-go` (QUIC protocol)
  * `github.com/xtaci/kcp-go/v5` (KCP protocol)
  * `github.com/coreos/go-oidc/v3` (OIDC Auth)
  * `github.com/prometheus/client_golang` (Metrics)
  * `golang.zx2c4.com/wireguard` (Virtual Network / TUN)
  * `github.com/fatedier/yamux` (Multiplexing)
* **Dependensi Utama (Web)**:
  * Vue 3, Vue Router, Pinia
  * Element Plus
  * Vite, TypeScript

## Panduan Kontribusi & Testing

Proyek ini menggunakan `Makefile` untuk manajemen tugas pengembangan:

* **Testing**:
  * `make test` atau `make gotest`: Menjalankan unit test.
  * `make e2e`: Menjalankan end-to-end test (menggunakan framework Ginkgo/Gomega).
  * `make alltest`: Menjalankan vet, unit test, dan e2e.
* **Code Quality**:
  * `make fmt`: Format kode (`go fmt`).
  * `make fmt-more`: Format ketat menggunakan `gofumpt`.
  * `make gci`: Mengorganisir import.
  * `make vet`: Menjalankan `go vet`.
* **E2E Compatibility**:
  * `make e2e-compatibility-smoke`
  * `make e2e-compatibility`

## Lisensi

Proyek ini dilisensikan di bawah **Apache License 2.0**. Lihat file `LICENSE` untuk detailnya.

## Kontak / Penulis

* **fatedier** - fatedier@gmail.com
* **guylewin** - guy@lewin.co.il (Kontributor modul Auth)