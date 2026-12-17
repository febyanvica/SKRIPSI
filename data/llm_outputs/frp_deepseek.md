# frp

`frp` adalah perangkat lunak open source yang ditulis dalam Go (module `github.com/fatedier/frp`) yang menyediakan komponen server (`frps`) dan client (`frpc`). Berdasarkan struktur folder dan kode sumber, repositori ini mencakup binary server dan client, dashboard web untuk keduanya, dukungan berbagai tipe proxy dan visitor, autentikasi (token dan OIDC), metrics server, serta gateway SSH tunnel.

## Daftar Isi

- [Deskripsi Proyek](#deskripsi-proyek)
- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Penggunaan](#penggunaan)
- [Konfigurasi](#konfigurasi)
- [Arsitektur](#arsitektur)
- [Pengembangan dan Pengujian](#pengembangan-dan-pengujian)
- [Kontribusi](#kontribusi)
- [Lisensi](#lisensi)
- [Metadata Paket](#metadata-paket)

## Deskripsi Proyek

Berdasarkan kode sumber, `frp` terdiri dari dua komponen utama:

- **`frps`** — server frp. Deskripsi CLI pada `cmd/frps/root.go`: `"frps is the server of frp (https://github.com/fatedier/frp)"`.
- **`frpc`** — client frp, yang terhubung ke server dan menjalankan proxy serta visitor.

Repositori juga menyertakan dashboard web untuk frps dan frpc (folder `web/frps` dan `web/frpc`), yang di-embed ke dalam binary melalui `web/frps/embed.go` dan `web/frpc/embed.go` (build tag `!noweb`).

Tujuan pasti proyek (misalnya "fast reverse proxy") tidak tercantum secara eksplisit dalam materi yang diberikan — **tidak dapat dipastikan dari kode sumber**.

## Fitur Utama

Fitur berikut dapat dipastikan dari struktur folder dan kode sumber:

- **Tipe proxy**: `tcp`, `udp`, `http`, `https`, `tcpmux`, `stcp`, `sudp`, `xtcp` (terlihat pada `client/proxy/`, `server/proxy/`, dan `pkg/msg/msg.go`).
- **Tipe visitor**: `stcp`, `sudp`, `xtcp` (`client/visitor/`).
- **Autentikasi**:
  - Token (`pkg/auth/token.go`), mendukung `AdditionalScopes` untuk heartbeat dan new work connections.
  - OIDC (`pkg/auth/oidc.go`), dengan dukungan `TrustedCaFile`, `InsecureSkipVerify`, dan `ProxyURL`.
  - Mode selalu lolos (`pkg/auth/pass.go`, `AlwaysPassVerifier`).
- **Transport**: TCP, KCP (`KCPBindPort`), QUIC (`QUICBindPort`), WebSocket (`websocketListener`), serta TLS (`pkg/transport/tls.go`). Terdapat juga penggunaan yamux (`github.com/fatedier/yamux`) dan tcpmux (`pkg/util/tcpmux`).
- **Dashboard web** untuk frps dan frpc (Vue 3 + Vite + Element Plus; lihat `web/frpc/package.json` dan `web/frps/package.json`).
- **Metrics server** terpisah untuk frps dan frpc (`metricsServer`), menyajikan `/metrics`; pada frps juga mendukung Prometheus (`prometheus/client_golang`). Endpoint `/healthz`, `/metrics`, dan pprof pada `webServer` masih berfungsi tetapi **deprecated** (lihat `Release.md`).
- **Gateway SSH tunnel** (`pkg/ssh/`, `cfg.SSHTunnelGateway.BindPort`), mendukung tipe proxy `tcp`, `http`, `https`, `tcpmux`, `stcp` dalam mode SSH.
- **NAT hole / xtcp** (`pkg/nathole/`, pesan `NatHole*` pada `pkg/msg/msg.go`).
- **Virtual network** (`pkg/vnet/`, `pkg/virtual/`) dengan dukungan TUN device.
- **Plugin** untuk client, server, dan visitor (`pkg/plugin/`).
- **Group / load balancing** untuk HTTP, HTTPS, TCP, dan TCPMux (`server/group/`).
- **Port management** dengan `AllowPorts` (`server/ports/`).
- **Registry client** (`server/registry/`).
- **Format konfigurasi**: TOML, YAML, JSON; format INI legacy masih didukung namun **deprecated** (peringatan pada `cmd/frps/root.go`).
- **Mode konfigurasi ketat** (`--strict_config`, default `true`): field tak dikenal menyebabkan error.
- **Fitur unsafe yang dapat diizinkan** melalui flag `--allow-unsafe` (`pkg/policy/security`).

## Prasyarat

- **Go 1.26.0** (dari `go.mod`).
- **Node.js dan npm** untuk membangun dashboard web (lihat `web/package.json`, `web/frpc/package.json`, `web/frps/package.json`; versi Node minimum tidak tercantum — **tidak dapat dipastikan dari kode sumber**).
- Untuk build binary, `Makefile` menggunakan `CGO_ENABLED=0` dan build tag `frps`/`frpc` (serta `noweb` bila folder `dist` web tidak ada).

## Instalasi

### Build dari sumber

Perintah yang tersedia pada `Makefile`:

```sh
make build     # build frps dan frpc ke ./bin
make frps      # build hanya frps
make frpc      # build hanya frpc
make all       # env, fmt, web, build
make web       # build dashboard frps dan frpc
make clean     # hapus binary dan file sementara
```

Binary dihasilkan di `./bin/frps` dan `./bin/frpc`.

### Build dashboard web

```sh
make web        # setara frps-web + frpc-web
make web-ci     # npm ci, lint, unit test, dan build untuk frps & frpc
```

Atau langsung di folder `web/frpc` / `web/frps`:

```sh
npm run dev        # jalankan dev server
npm run build      # type-check + build
npm run preview    # preview hasil build
npm run lint       # eslint --fix
npm run lint:check # eslint
```

### Unduh rilis

`hack/download.sh` mengunduh rilis frp dari GitHub Releases. Variabel lingkungan yang didukung: `FRP_VERSION`, `TARGET_OS`, `TARGET_ARCH`, `TARGET_DIRNAME`. Jika `FRP_VERSION` tidak diisi, skrip mencoba menentukan versi terbaru dari halaman releases GitHub.

### Docker

Tersedia `dockerfiles/Dockerfile-for-frpc` dan `dockerfiles/Dockerfile-for-frps` (isi tidak disertakan dalam materi — detail build image **tidak dapat dipastikan dari kode sumber**).

## Penggunaan

### Menjalankan server

```sh
./bin/frps -c ./frps.toml
```

Flag yang terdaftar pada `cmd/frps/root.go`:

| Flag | Deskripsi |
| --- | --- |
| `-c, --config` | file konfigurasi frps |
| `-v, --version` | menampilkan versi frps |
| `--strict_config` | mode parsing konfigurasi ketat (default `true`) |
| `--allow-unsafe` | daftar fitur unsafe yang diizinkan |

Jika `--config` tidak diberikan, konfigurasi diambil dari flag command line (`serverCfg`).

### Menjalankan client

Entry point `cmd/frpc/main.go` memanggil `sub.Execute()`; detail subcommand frpc (mis. `reload`) tidak disertakan lengkap dalam materi — **tidak dapat dipastikan dari kode sumber** selain penyebutan `frpc reload` pada `Release.md`.

### Contoh konfigurasi

`conf/frps.toml`:

```toml
bindPort = 7000
```

`conf/frpc.toml`:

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

Contoh lengkap tersedia di `conf/frpc_full_example.toml` dan `conf/frps_full_example.toml`. Format INI legacy tersedia di `conf/legacy/frpc_legacy_full.ini` dan `conf/legacy/frps_legacy_full.ini` (deprecated).

### SSH tunnel gateway

Jika `SSHTunnelGateway.BindPort` diatur pada konfigurasi frps, gateway SSH tersedia. Format perintah (dari `pkg/ssh/server.go`):

```
ssh v0@{address} [command]
```

Tipe proxy yang didukung pada mode SSH: `tcp`, `http`, `https`, `tcpmux`, `stcp`.

### Metrics

`Release.md` menyatakan:

- `metricsServer` tersedia di frps dan frpc sebagai listener terpisah untuk health check, metrics, dan profiling opsional.
- Nonaktif kecuali `metricsServer.port` diatur; default host `127.0.0.1`; memiliki kredensial dan TLS sendiri.
- Pada frps, `/metrics` menyajikan runtime dan business metrics (tidak perlu `enablePrometheus`); pada frpc hanya Go runtime metrics.
- `/healthz`, `/metrics`, dan pprof pada `webServer` serta `enablePrometheus` masih berfungsi tetapi **deprecated** dan dapat dihapus pada v0.80.0 atau setelahnya.

## Konfigurasi

- Format utama: TOML (`github.com/pelletier/go-toml/v2`), dengan dukungan YAML (`go.yaml.in/yaml`) dan JSON.
- Format INI legacy didukung melalui `gopkg.in/ini.v1`, tetapi memunculkan peringatan deprecation.
- Field konfigurasi server dan client didefinisikan di `pkg/config/v1/`; flag command line didaftarkan oleh `config.RegisterServerConfigFlags`, `config.RegisterClientCommonConfigFlags`, dan `config.RegisterProxyFlags`.
- Validasi konfigurasi dilakukan oleh `pkg/config/v1/validation` (termasuk `ValidateServerConfig` dan `ValidateOIDCClientCredentialsConfig`).

## Arsitektur

Struktur folder utama:

| Path | Keterangan |
| --- | --- |
| `cmd/frpc`, `cmd/frps` | entry point binary client dan server (Cobra). |
| `client/` | logika client: control, connector, proxy manager, visitor manager, health check, API router. |
| `server/` | logika server: control manager, proxy, group, visitor, registry, ports, metrics, API router. |
| `pkg/` | paket bersama: `auth`, `config`, `msg`, `nathole`, `plugin`, `policy`, `proto`, `sdk`, `ssh`, `transport`, `util`, `virtual`, `vnet`, `metrics`, `errors`, `naming`. |
| `web/frpc`, `web/frps`, `web/shared` | dashboard web (Vue 3) yang di-embed ke binary. |
| `conf/` | contoh konfigurasi TOML dan INI legacy. |
| `dockerfiles/` | Dockerfile untuk frpc dan frps. |
| `hack/` | skrip e2e, download, dan compatibility test. |
| `assets/` | pengelolaan aset web yang di-embed. |
| `test/e2e` | (dirujuk oleh `hack/run-e2e.sh`) test end-to-end berbasis Ginkgo/Gomega. |

Alur komunikasi client–server menggunakan pesan bertipe pada `pkg/msg/msg.go` (mis. `Login`, `NewProxy`, `ReqWorkConn`, `StartWorkConn`, `NewVisitorConn`, `Ping`/`Pong`, `UDPPacket`, `NatHole*`), dengan `pkg/msg/ctl.go` sebagai message controller. Server memiliki `ControlManager` (`server/control.go`) yang mengelola control per `runID` dan mendukung penggantian control secara aman.

## Pengembangan dan Pengujian

Dari `Makefile` dan `AGENTS.md`:

```sh
make test           # unit test (assets, cmd, client, server, pkg)
make gotest         # sama dengan test
make e2e            # end-to-end test via ./hack/run-e2e.sh
make e2e-trace      # e2e dengan DEBUG=true LOG_LEVEL=trace
make alltest        # vet + gotest + e2e
make vet            # go vet
make fmt            # go fmt
make fmt-more       # gofumpt
make gci            # gci import organizer
```

E2E test menggunakan Ginkgo/Gomega; variabel lingkungan yang didukung `hack/run-e2e.sh`: `DEBUG`, `LOG_LEVEL`, `FRPC_PATH`, `FRPS_PATH`, `CONCURRENCY` (default `16`).

Compatibility test:

```sh
make e2e-compatibility-smoke
make e2e-compatibility
make e2e-compatibility-floor
make e2e-compatibility-last-frpc
make e2e-compatibility-last-frps
```

Variabel terkait: `FRP_COMPAT_BASELINE_COUNT` (default `8`), `FRP_COMPAT_FLOOR_VERSION` (default `0.61.0`).

Unit test dashboard web:

```sh
cd web && npm run test:unit
cd web && npm run test:unit:watch
```

## Kontribusi

Petunjuk kontribusi tidak tercantum secara eksplisit dalam materi selain `AGENTS.md` (panduan perintah pengembangan) dan rujukan ke `doc/agents/release.md` untuk proses rilis. Panduan kontribusi formal (mis. `CONTRIBUTING.md`) **tidak dapat dipastikan dari kode sumber**.

## Lisensi

Apache License 2.0 — lihat file `LICENSE`.

## Metadata Paket

- **Nama module**: `github.com/fatedier/frp`
- **Versi Go**: `1.26.0`
- **Bahasa**: Go (backend), TypeScript/Vue 3 (dashboard web)
- **Dependensi utama Go** (dari `go.mod`): `github.com/fatedier/golib`, `github.com/fatedier/yamux`, `github.com/coreos/go-oidc/v3`, `github.com/quic-go/quic-go`, `github.com/xtaci/kcp-go/v5`, `github.com/gorilla/mux`, `github.com/gorilla/websocket`, `github.com/prometheus/client_golang`, `github.com/spf13/cobra`, `github.com/spf13/pflag`, `github.com/pelletier/go-toml/v2`, `gopkg.in/ini.v1`, `golang.zx2c4.com/wireguard`, `k8s.io/client-go`, `k8s.io/apimachinery`.
- **Dependensi dashboard frpc** (`web/frpc/package.json`): `element-plus`, `pinia`, `vue`, `vue-router`; devDeps termasuk `vite`, `typescript`, `vitest`, `eslint`, `sass`, `unplugin-*`.
- **Dependensi dashboard frps** (`web/frps/package.json`): `element-plus`, `vue`, `vue-router`; devDeps serupa dengan frpc.
- **Workspace web** (`web/package.json`): `frp-web`, workspaces `shared`, `frpc`, `frps`.

## Kontak / Penulis

Kode sumber memuat notice hak cipta "fatedier, fatedier@gmail.com" pada beberapa file (mis. `cmd/frpc/main.go`, `cmd/frps/main.go`, `client/control.go`, `server/control.go`). Informasi kontak resmi proyek di luar itu **tidak dapat dipastikan dari kode sumber**.

## Badges

Tidak ada badge yang tercantum dalam materi yang diberikan — **tidak dapat dipastikan dari kode sumber**.