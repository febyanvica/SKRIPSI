# frp

![Go](https://img.shields.io/badge/Go-1.26.0-00ADD8?logo=go&logoColor=white)
![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)

**frp** adalah perangkat lunak open source berbahasa Go (modul `github.com/fatedier/frp`) yang terdiri dari dua program: **`frps`** (server) dan **`frpc`** (klien). Klien `frpc` melakukan login ke server `frps`, lalu mendaftarkan *proxy* sehingga layanan yang berjalan di sisi klien dapat diakses melalui server. Contoh konfigurasi bawaan (`conf/frpc.toml`) meneruskan port SSH lokal (22) ke port 6000 di server.

> README ini disusun hanya dari struktur folder, metadata paket, dan sebagian kode sumber yang tersedia. Bagian yang tidak dapat dipastikan ditandai secara eksplisit. Lihat [Catatan Cakupan](#catatan-cakupan).

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Pengembangan, Pengujian, dan Kontribusi](#pengembangan-pengujian-dan-kontribusi)
- [Metadata Paket](#metadata-paket)
- [Catatan Rilis Terbaru](#catatan-rilis-terbaru)
- [Lisensi](#lisensi)
- [Kontak / Penulis](#kontak--penulis)
- [Catatan Cakupan](#catatan-cakupan)

## Fitur Utama

**Jenis proxy**

- Proxy server (`server/proxy`): `tcp`, `udp`, `http`, `https`, `tcpmux`, `stcp`, `sudp`, `xtcp`.
- Visitor di sisi klien (`client/visitor`): `stcp`, `sudp`, `xtcp`.
- Pesan `NewProxy` mendukung opsi enkripsi (`UseEncryption`), kompresi (`UseCompression`), batas bandwidth (`BandwidthLimit`), grup (`Group`, `GroupKey`), `Metas`, dan `Annotations`.
- Opsi khusus HTTP/HTTPS: `CustomDomains`, `SubDomain`, `Locations`, `HTTPUser`/`HTTPPwd`, `HostHeaderRewrite`, `Headers`, `ResponseHeaders`, `RouteByHTTPUser`.
- Opsi `stcp`/`sudp`/`xtcp`: `Sk` dan `AllowUsers`. Opsi `tcpmux`: `Multiplexer`.

**Transport koneksi klien ke server**

- TCP (`bindPort`), KCP (`KCPBindPort`), QUIC (`QUICBindPort`), WebSocket, dan TLS.
- Sesi dimultiplek dengan `yamux` (`github.com/fatedier/yamux`).
- Heartbeat (ping/pong) dengan pengaturan `HeartbeatInterval` dan `HeartbeatTimeout`; klien login ulang secara otomatis dengan backoff jika koneksi terputus.

**Autentikasi dan keamanan**

- Metode autentikasi `token` dan `oidc` (client credentials), dengan cakupan tambahan `HeartBeats` dan `NewWorkConns`.
- Token dapat diambil dari sumber dinamis (`auth.tokenSource`).
- Konfigurasi TLS server (`CertFile`, `KeyFile`, `TrustedCaFile`).
- Fitur "unsafe" harus diizinkan secara eksplisit lewat flag `--allow-unsafe`.
- Mode parsing konfigurasi ketat (`--strict_config`, default `true`): field tidak dikenal menyebabkan error.

**Fitur server (`frps`)**

- Virtual host HTTP dan HTTPS, halaman 404 kustom (`Custom404Page`), serta multiplexer `tcpmux` jenis HTTP CONNECT.
- Pembatasan port yang diizinkan (`AllowPorts`) dan manajemen port TCP/UDP.
- Grup proxy (load balancing grup) untuk TCP, HTTP, HTTPS, dan tcpmux (`server/group`).
- Plugin server berbasis HTTP (`HTTPPlugins`).
- SSH Tunnel Gateway (`SSHTunnelGateway`): proxy bertipe `tcp`, `http`, `https`, `tcpmux`, dan `stcp` dapat dibuat melalui perintah `ssh`.
- Registri klien (`clientRegistry`) yang melacak klien berdasarkan `user` dan `clientID`.
- Dashboard web dan API admin (`webServer`) serta server metrik terpisah (`metricsServer`).

**Fitur klien (`frpc`)**

- Dashboard web dan API admin (`webServer`) dengan halaman Proxies, Visitors, dan Config.
- Penyimpanan konfigurasi (*Store*) untuk membuat/mengubah proxy dan visitor dari dashboard, bila diaktifkan di konfigurasi frpc.
- Reload konfigurasi tanpa memutus koneksi yang ada (`frpc reload`), termasuk pembaruan sertifikat untuk proxy `https2http` dan `https2https`.
- Verifikasi sertifikat server memakai CA sistem, opsional digabung dengan CA dari `trustedCaFile`.
- Virtual network berbasis perangkat TUN (`pkg/vnet`; implementasi untuk Linux dan macOS, platform lain memakai stub `tun_unsupported.go`).
- Opsi `loginFailExit` untuk keluar bila login pertama gagal, dan pengaturan DNS server kustom.
- Health check klien (`client/health`) dan plugin klien (`pkg/plugin/client`).

**Penembusan NAT**

- Paket `pkg/nathole` dengan pesan `NatHoleVisitor`, `NatHoleClient`, `NatHoleResp`, `NatHoleSid`, dan `NatHoleReport`, digunakan oleh proxy/visitor `xtcp`.

**Metrik dan observabilitas**

- `metricsServer` (frps dan frpc): listener terpisah untuk health check, `/metrics`, dan profiling opsional; nonaktif kecuali `metricsServer.port` diisi.
- frps mengekspos metrik runtime dan bisnis (Prometheus); frpc hanya mengekspos metrik runtime Go.

**Format konfigurasi**

- TOML, YAML, dan JSON. Format INI masih dapat dimuat tetapi ditandai deprecated (peringatan ditampilkan saat dimuat). Contoh INI ada di `conf/legacy/`.

## Prasyarat

| Kebutuhan | Keterangan |
|---|---|
| Go | `1.26.0` (sesuai `go.mod`) |
| `make` | Untuk target build/test pada `Makefile` |
| Node.js dan `npm` | Hanya untuk membangun dashboard web (`web/`). Versi Node.js tidak dapat dipastikan dari materi yang diberikan |
| `ginkgo` | Untuk e2e. `hack/run-e2e.sh` memasang `github.com/onsi/ginkgo/v2/ginkgo@v2.23.4` jika belum ada |
| `curl`, `tar`/`unzip` | Hanya untuk `hack/download.sh` |

Sistem operasi dan arsitektur target yang didaftarkan oleh `package.sh`:

- OS: `linux`, `windows`, `darwin`, `freebsd`, `openbsd`, `android`
- Arsitektur: `386`, `amd64`, `arm`, `arm64`, `mips64`, `mips64le`, `mips`, `mipsle`, `riscv64`, `loong64` (varian `hf` juga didukung oleh skrip paket)

Paket hanya dibuat untuk kombinasi yang berhasil dikompilasi oleh `Makefile.cross-compiles` (isi berkas ini tidak disertakan dalam materi).

## Instalasi

### Mengunduh rilis biner

`hack/download.sh` mengunduh arsip rilis dari `https://github.com/fatedier/frp/releases` dan mengekstraknya.

```sh
# Versi terbaru dideteksi otomatis; atur FRP_VERSION untuk versi tertentu
FRP_VERSION=<versi> sh hack/download.sh
```

Variabel lingkungan yang dibaca skrip: `FRP_VERSION`, `TARGET_OS`, `TARGET_ARCH`, `TARGET_DIRNAME`. Nama arsip mengikuti pola `frp_<versi>_<os>_<arch>.tar.gz` (`.zip` untuk Windows).

### Membangun dari sumber

```sh
git clone https://github.com/fatedier/frp.git
cd frp

make build      # membangun frps dan frpc -> bin/frps, bin/frpc
make frps       # hanya server
make frpc       # hanya klien
make all        # env + fmt + web + build
```

Catatan build (dari `Makefile`):

- Biner dibangun dengan `CGO_ENABLED=0`, `-trimpath`, dan `-ldflags "-s -w"`.
- Dashboard web di-*embed* ke biner dari folder `web/frps/dist` dan `web/frpc/dist`. Jika salah satu folder `dist` belum ada, `Makefile` otomatis menambahkan build tag `noweb` sehingga biner dibangun tanpa dashboard.
- Untuk membangun dashboard terlebih dahulu: `make web` (atau `make frps-web` / `make frpc-web`).

### Paket multi-platform

```sh
sh package.sh
```

Skrip ini membangun semua target lintas platform, lalu menghasilkan arsip di `release/packages/` (`.tar.gz`, atau `.zip` untuk Windows). Setiap arsip berisi `frpc`, `frps`, `LICENSE`, `frpc.toml`, dan `frps.toml`.

### Docker

Repositori memiliki `dockerfiles/Dockerfile-for-frpc` dan `dockerfiles/Dockerfile-for-frps`. Isi berkas tersebut tidak disertakan sehingga perintah build/run Docker tidak dapat dipastikan dari kode sumber.

## Cara Penggunaan

### 1. Konfigurasi server (`conf/frps.toml`)

```toml
bindPort = 7000
```

### 2. Konfigurasi klien (`conf/frpc.toml`)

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

Dengan konfigurasi ini, koneksi ke `remotePort` 6000 di server diteruskan ke `localIP:localPort` (`127.0.0.1:22`) di sisi klien.

### 3. Menjalankan server

```sh
./bin/frps -c ./conf/frps.toml
```

Flag `frps` yang terlihat di `cmd/frps/root.go`:

| Flag | Keterangan |
|---|---|
| `-c`, `--config` | Berkas konfigurasi frps |
| `-v`, `--version` | Menampilkan versi frps |
| `--strict_config` | Mode parsing ketat, default `true` |
| `--allow-unsafe` | Daftar fitur unsafe yang diizinkan (nilai valid berasal dari `security.ServerUnsafeFeatures`) |

Bila `-c` tidak diberikan, konfigurasi dibangun dari flag baris perintah yang didaftarkan oleh `config.RegisterServerConfigFlags`; daftar lengkap flag tersebut tidak dapat dipastikan dari materi yang diberikan.

### 4. Menjalankan klien

```sh
./bin/frpc ...
```

Subperintah dan flag `frpc` didefinisikan di `cmd/frpc/sub`, yang tidak disertakan dalam materi. Karena itu, sintaks pasti menjalankan `frpc` (termasuk flag berkas konfigurasi) tidak dapat dipastikan dari kode sumber. Satu-satunya subperintah yang disebut dalam materi adalah `frpc reload` (lihat `Release.md`). Gunakan bantuan bawaan biner untuk melihat flag yang tersedia.

### 5. Dashboard dan metrik

- Dashboard frps (rute hash): `/` (ServerOverview), `/clients`, `/clients/:key`, `/proxies/:type?`, `/proxy/:name`.
- Dashboard frpc (rute hash): `/proxies`, `/proxies/detail/:name`, `/proxies/create`, `/proxies/:name/edit`, `/visitors`, `/visitors/detail/:name`, `/visitors/create`, `/visitors/:name/edit`, `/config`.
- Dashboard hanya aktif bila `webServer.port` diisi (dilihat dari kondisi `WebServer.Port > 0` pada `NewService`).
- Server metrik terpisah aktif bila `metricsServer.port` diisi. Alamat default `127.0.0.1`, dengan kredensial dan TLS tersendiri.

### 6. Autentikasi

Metode `token` dan `oidc` tersedia pada konfigurasi `auth`. Nama field konfigurasi TOML yang lengkap tidak dapat dipastikan dari materi (paket `pkg/config/v1` tidak disertakan). Rujuk contoh lengkap pada `conf/frps_full_example.toml` dan `conf/frpc_full_example.toml`.

## Arsitektur

### Struktur folder

```text
.
├── assets/          # Penyaji file statis dashboard (embed atau dari disk)
├── client/          # Implementasi frpc: service, control, proxy, visitor, health, API admin
├── cmd/
│   ├── frpc/        # Entry point klien (subperintah di cmd/frpc/sub)
│   └── frps/        # Entry point server (cobra: root.go, verify.go)
├── conf/            # Contoh konfigurasi (TOML) dan contoh legacy (INI)
├── dockerfiles/     # Dockerfile untuk frpc dan frps
├── hack/            # Skrip download rilis dan e2e
├── pkg/             # Pustaka bersama (lihat tabel di bawah)
├── server/          # Implementasi frps: service, control, proxy, group, ports, registry, visitor, API
├── web/             # Dashboard web (Vue 3 + Element Plus): frpc, frps, shared
├── Makefile, Makefile.cross-compiles, package.sh
└── AGENTS.md, CLAUDE.md, Release.md, LICENSE, go.mod, go.sum
```

### Paket utama di `pkg/`

| Paket | Peran (berdasarkan nama folder/kode) |
|---|---|
| `auth` | Autentikasi token dan OIDC (`ClientAuth`/`ServerAuth`, `Setter`/`Verifier`) |
| `config` | Pemuatan konfigurasi, flag, template, `v1` (tipe konfigurasi), `source`, `legacy` |
| `msg` | Definisi dan pembacaan/penulisan pesan protokol kontrol |
| `nathole` | Penembusan NAT untuk `xtcp` |
| `plugin` | Plugin `client`, `server`, dan `visitor` |
| `ssh` | SSH Tunnel Gateway |
| `vnet` | Jaringan virtual berbasis TUN |
| `metrics` | Kolektor metrik: `mem`, `prometheus`, `text`, `aggregate` |
| `transport` | TLS dan transporter pesan |
| `util` | Utilitas (http, log, net, vhost, tcpmux, limit, dll.) |
| `virtual` | Klien virtual (dipakai SSH tunnel gateway) |
| `proto`, `policy`, `naming`, `errors`, `sdk` | Tidak dapat dipastikan secara rinci dari materi |

### Alur kerja

1. **Login.** `frpc` mengirim pesan `Login` (versi, hostname, OS, arsitektur, user, `PrivilegeKey`, `RunID`, `ClientID`, dll.). Server membalas `LoginResp` berisi `RunID`.
2. **Registrasi proxy.** Setelah login, klien mengirim `NewProxy` per proxy dan menerima `NewProxyResp` (berisi `RemoteAddr` atau `Error`).
3. **Work connection.** Saat ada koneksi masuk, server mengirim `ReqWorkConn`; klien membuka koneksi baru dan mengirim `NewWorkConn`; server membalas `StartWorkConn` yang memuat nama proxy dan alamat sumber/tujuan; klien lalu meneruskan trafik ke layanan lokal.
4. **Heartbeat.** Klien mengirim `Ping`, server membalas `Pong`. Bila `Pong` tidak diterima melebihi `HeartbeatTimeout`, sesi ditutup dan klien mencoba login ulang.
5. **Visitor dan NAT hole.** Pesan `NewVisitorConn` dan `NatHole*` dipakai untuk proxy/visitor `stcp`, `sudp`, dan `xtcp`.

Di sisi klien, `Service` mengelola siklus hidup login/reconnect dan server admin/metrik, sedangkan `Control` mengelola `proxy.Manager` dan `visitor.Manager`. Di sisi server, `ControlManager` mengindeks `Control` berdasarkan `runID`, menangani penggantian sesi lama oleh sesi baru, dan menyimpan antrean work connection.

### Server listener (`server/service.go`)

Server dapat menerima koneksi pada port yang sama untuk beberapa protokol (dimultipleks oleh `mux`): koneksi frp biasa, WebSocket, TLS, serta HTTP/HTTPS vhost bila `bindPort` sama dengan `vhostHTTPPort`/`vhostHTTPSPort` dan alamat bind sama. KCP dan QUIC memakai port UDP tersendiri.

### Dashboard web

Monorepo npm di `web/` dengan workspace `shared`, `frpc`, dan `frps`. Dashboard dibangun dengan Vue 3, Vue Router, Element Plus, dan Vite (frpc juga memakai Pinia), lalu di-embed ke biner Go lewat `//go:embed dist` pada `web/frpc/embed.go` dan `web/frps/embed.go` (aktif bila tag `noweb` tidak dipakai).

## Pengembangan, Pengujian, dan Kontribusi

Petunjuk berikut bersumber dari `Makefile` dan `AGENTS.md`. Berkas panduan kontribusi khusus (misalnya `CONTRIBUTING.md`) tidak ada pada struktur folder.

### Perintah pengembangan

| Perintah | Fungsi |
|---|---|
| `make build` / `make frps` / `make frpc` / `make all` | Build |
| `make web` | Build dashboard frps dan frpc |
| `make fmt` | `go fmt ./...` |
| `make fmt-more` | `gofumpt -l -w .` |
| `make gci` | Merapikan urutan import dengan `gci` |
| `make vet` | `go vet` |
| `golangci-lint run` | Lint menyeluruh (disebut di `AGENTS.md` sebagai dikonfigurasi lewat `.golangci.yml`; berkas itu tidak tampak pada struktur folder yang diberikan) |
| `make clean` | Menghapus biner dan berkas sementara |

### Pengujian

| Perintah | Fungsi |
|---|---|
| `make test` (`gotest`) | Unit test Go untuk `./assets`, `./cmd`, `./client`, `./server`, `./pkg` |
| `make e2e` | Tes end-to-end (Ginkgo/Gomega) lewat `hack/run-e2e.sh` |
| `make e2e-trace` | e2e dengan log level trace |
| `make alltest` | `vet` + `gotest` + `e2e` |
| `make e2e-compatibility-smoke`, `e2e-compatibility`, `e2e-compatibility-floor` | Tes kompatibilitas dengan versi frp sebelumnya (`FRP_COMPAT_BASELINE_COUNT`, `FRP_COMPAT_FLOOR_VERSION`, default `8` dan `0.61.0`) |
| `make e2e-compatibility-last-frpc` / `e2e-compatibility-last-frps` | e2e dengan biner rilis terakhir (diunduh lewat `hack/download.sh`) |
| `make web-ci` | `npm ci`, lint, unit test (`vitest`), dan build untuk frps dan frpc |

Variabel lingkungan `run-e2e.sh`: `DEBUG`, `LOG_LEVEL`, `FRPC_PATH`, `FRPS_PATH`, `CONCURRENCY` (default `16`).

Menurut `AGENTS.md`, mock server untuk e2e berada di `/test/e2e/mock/` dan prosedur rilis ada di `doc/agents/release.md`. Kedua lokasi tersebut tidak terlihat pada struktur folder yang diberikan.

Konfigurasi CI tersedia di `.circleci/config.yml` (isinya tidak disertakan).

## Metadata Paket

| Item | Nilai |
|---|---|
| Nama modul | `github.com/fatedier/frp` |
| Versi Go | `1.26.0` |
| Versi rilis frp | Tidak dapat dipastikan dari kode sumber (biner melaporkan versinya lewat `--version`) |
| Dashboard `frp-web` | workspace `shared`, `frpc`, `frps` (private) |
| Dashboard `frpc-dashboard`, `frps-dashboard` | versi `0.0.1` (private) |

### Dependensi Go langsung (`go.mod`)

| Modul | Versi |
|---|---|
| `github.com/armon/go-socks5` | `v0.0.0-20160902184237-e75332964ef5` |
| `github.com/coreos/go-oidc/v3` | `v3.21.0` |
| `github.com/fatedier/golib` | `v0.8.2` |
| `github.com/fatedier/yamux` | `v0.3.0` |
| `github.com/google/uuid` | `v1.6.0` |
| `github.com/gorilla/mux` | `v1.8.1` |
| `github.com/gorilla/websocket` | `v1.5.4-0.20250319132907-e064f32e3674` |
| `github.com/onsi/ginkgo/v2` | `v2.34.0` |
| `github.com/onsi/gomega` | `v1.44.0` |
| `github.com/pelletier/go-toml/v2` | `v2.4.3` |
| `github.com/pires/go-proxyproto` | `v0.15.0` |
| `github.com/prometheus/client_golang` | `v1.25.0` |
| `github.com/prometheus/client_model` | `v0.6.3` |
| `github.com/prometheus/common` | `v0.72.0` |
| `github.com/quic-go/quic-go` | `v0.65.0` |
| `github.com/rodaine/table` | `v1.4.1` |
| `github.com/samber/lo` | `v1.53.0` |
| `github.com/songgao/water` | `v0.0.0-20200317203138-2b4b6d7c09d8` |
| `github.com/spf13/cobra` | `v1.10.2` |
| `github.com/spf13/pflag` | `v1.0.10` |
| `github.com/stretchr/testify` | `v1.12.1` |
| `github.com/tidwall/gjson` | `v1.20.0` |
| `github.com/vishvananda/netlink` | `v1.3.1` |
| `github.com/xtaci/kcp-go/v5` | `v5.6.73` |
| `golang.org/x/crypto` | `v0.58.0` |
| `golang.org/x/net` | `v0.62.0` |
| `golang.org/x/oauth2` | `v0.37.0` |
| `golang.org/x/sync` | `v0.24.0` |
| `golang.org/x/sys` | `v0.50.0` |
| `golang.org/x/time` | `v0.16.0` |
| `golang.zx2c4.com/wireguard` | `v0.0.0-20261024220952-b3bc704ef0ee` |
| `gopkg.in/ini.v1` | `v1.67.3` |
| `k8s.io/apimachinery` | `v0.37.2` |
| `k8s.io/client-go` | `v0.37.2` |
| `k8s.io/utils` | `v0.0.0-20261023123148-ca04ba58ecab` |

Dependensi tidak langsung (`// indirect`) tercantum lengkap di `go.mod`.

### Dependensi dashboard web

- `frpc-dashboard`: `element-plus ^2.14.3`, `pinia ^3.0.4`, `vue ^3.5.40`, `vue-router ^5.2.0`.
- `frps-dashboard`: `element-plus ^2.14.3`, `vue ^3.5.40`, `vue-router ^5.2.0`.
- Tooling dev (keduanya): `vite ^7.3.0`, `typescript ^5.9.3`, `vue-tsc ^3.3.8`, `eslint ^10.8.0`, `prettier ^3.9.6`, `sass ^1.102.0`, dan lainnya sesuai `package.json`.
- Root `web/`: `vitest 4.1.10`, `jsdom 29.1.1`, `@vue/test-utils 2.4.11`, `vue ^3.5.40`.

Skrip npm dashboard: `dev`, `build`, `build-only`, `type-check`, `preview`, `lint`, `lint:check`. Skrip root: `test:unit`, `test:unit:watch`.

## Catatan Rilis Terbaru

Ringkasan dari `Release.md`:

**Fitur**

- frpc dapat memverifikasi sertifikat server memakai CA sistem, opsional digabung dengan CA dari `trustedCaFile`.
- `frpc reload` memperbarui berkas sertifikat untuk proxy `https2http` dan `https2https` yang tidak berubah tanpa memutus koneksi. Jika pembaruan gagal, sertifikat lama dipertahankan dan error dilaporkan pada status proxy dan log.
- `metricsServer` ditambahkan pada frps dan frpc (lihat bagian Fitur Utama). Endpoint `/healthz`, `/metrics`, dan pprof pada `webServer`, `webServer.pprofEnable`, serta `enablePrometheus` masih berfungsi tetapi **deprecated**; gunakan `metricsServer`. Endpoint lama tetap berfungsi sampai v0.80.0 dirilis dan dapat dihapus pada v0.80.0 atau setelahnya.

**Perbaikan**

- Perubahan konfigurasi proxy dan visitor tidak lagi hilang saat frpc di-reload ketika sedang reconnect.
- Pembaruan yamux memperbaiki busy loop CPU 100% setelah sesi berhenti dan penutupan sesi yang bisa menggantung.
- frps langsung menutup sesi multiplex dari control connection yang diganti atau gagal.
- Perbaikan data race saat frpc memperbarui prefix log.
- Perbaikan listener route HTTPS dan tcpmux yang meninggalkan koneksi tertunda saat listener dihapus.

## Lisensi

Proyek ini dilisensikan di bawah **Apache License, Version 2.0**. Lihat berkas [LICENSE](LICENSE).

## Kontak / Penulis

Header hak cipta pada kode sumber mencantumkan:

- fatedier, `fatedier@gmail.com` (hak cipta 2016, 2017, 2018)
- guylewin, `guy@lewin.co.il` (berkas `pkg/auth/auth.go`, `oidc.go`, `token.go`, hak cipta 2020)
- "The frp Authors" (hak cipta 2023 dan 2025 pada sebagian berkas)

Situs web resmi, kanal komunitas, dan tautan dokumentasi tidak dapat dipastikan dari materi yang diberikan.

## Catatan Cakupan

Materi sumber yang dianalisis terpotong pada beberapa titik, sehingga bagian berikut tidak dapat dipastikan:

- `client/service.go` hanya terbaca sampai baris ke-400 dari 621; `pkg/ssh/server.go` sampai baris ke-400 dari 406; `server/control.go` sampai baris ke-400 dari 921; `server/service.go` sampai baris ke-400 dari 1000.
- Seluruh file setelah batas 150.000 karakter dilewati, termasuk `cmd/frpc/sub`, `cmd/frps/verify.go`, `pkg/config/v1`, `Makefile.cross-compiles`, `dockerfiles/`, `conf/*_full_example.toml`, `.circleci/config.yml`, dan sebagian besar `pkg/` serta `client/`/`server/` lainnya.
- Akibatnya, daftar lengkap field konfigurasi, flag `frpc`, subperintah `frpc`, dan perintah Docker tidak dicantumkan.