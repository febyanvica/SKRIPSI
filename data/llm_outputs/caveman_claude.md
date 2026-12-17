# Caveman

[![Lisensi: Apache-2.0](https://img.shields.io/badge/lisensi-Apache--2.0-blue.svg)](./LICENSE)
[![Versi Installer](https://img.shields.io/badge/installer-v5.1.0-informational.svg)](./package.json)
[![Node.js](https://img.shields.io/badge/node-%3E%3D18-339933.svg)](#prasyarat)
[![Go](https://img.shields.io/badge/go-1.26.11-00ADD8.svg)](./go.mod)

Caveman adalah perangkat untuk **mengurangi pemakaian token pada agen pemrograman berbasis AI** melalui kompresi konteks lokal yang dapat dipulihkan (*recoverable*), pengukuran (*metering*) yang jujur, dan memori agen yang tahan lama. Paket installer-nya mendeteksi agen pemrograman AI yang terpasang di komputer Anda dan memasang Caveman untuk masing-masing agen.

> Semua angka penghematan yang dilaporkan oleh komponen lokal Caveman berstatus `inferred` (perkiraan), bukan hasil terverifikasi.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Arsitektur](#arsitektur)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Konfigurasi (Variabel Lingkungan)](#konfigurasi-variabel-lingkungan)
- [Deployment Proxy](#deployment-proxy)
- [Metadata Paket](#metadata-paket)
- [Struktur Repositori](#struktur-repositori)
- [Pengembangan dan Pengujian](#pengembangan-dan-pengujian)
- [Kontribusi](#kontribusi)
- [Lisensi](#lisensi)
- [Penulis dan Kontak](#penulis-dan-kontak)

## Fitur Utama

- **Installer multi-agen** — `caveman-install` mendeteksi agen pemrograman AI yang terpasang dan memasang Caveman untuk setiap agen.
- **Dukungan banyak agen (harness)** — profil dan adapter tersedia untuk `aider`, `claude`, `codex`, `gemini`, `hermes`, `kilo`, `openclaw`, `opencode`, `pi`, dan `qwen`.
- **Kompresi konteks yang dapat dipulihkan** — engine kompresi memiliki penyimpan pemulihan (CCR) sehingga konten asli dapat diambil kembali lewat *handle* (`caveman_retrieve`, `recover`).
- **Pemampat per jenis konten** — kode sumber lokal mencakup pemampat untuk kode, JSON, log, HTML, diff, data tabular, hasil pencarian, output terminal, laporan pengujian, skema tool, dan format TOON.
- **Proxy lokal byte-safe** — `caveman-proxy` melayani lalu lintas agen di `127.0.0.1:8787`, mencatat pengeluaran secara lokal, dan tanpa ketergantungan cloud.
- **Server MCP** — `caveman-mcp` menyediakan tool kompresi/pemulihan/statistik lewat stdio, termasuk subperintah `codemode` dan `tools`.
- **Pengemudi browser** — `caveman-browse` menghasilkan snapshot aksesibilitas terkompresi, aksi berbasis `uid`, dan pemulihan CCR melalui Chrome (CDP).
- **Pemampat katalog tool** — `caveman-shrink` memampatkan katalog tool MCP/OpenAI sambil mempertahankan token seleksi.
- **Memori agen yang tahan lama** — `cavemem` menyimpan, mencari, mengganti (dengan riwayat), dan menghapus memori; tersedia klien JavaScript dan Python.
- **SDK klien** — klien TypeScript (`@caveman-ai/sdk`) dan Python (`caveman-sdk`) untuk *tracing* gateway, penundaan tool (*tool deferral*), *checkpoint*, dan kompresi yang dapat dipulihkan.
- **Ekstensi untuk agen Pi** — `@caveman-ai/pi` menyediakan routing proxy, tool `caveman_retrieve`, event siklus hidup native, injeksi Core, dan pengecilan output tool.
- **Plugin opencode** — pelacakan mode ringkas (*terse*) dan perintah slash.
- **Ekstensi browser** — manifest Chrome dan Firefox tersedia di folder `extension/`.
- **Skills dan perintah** — folder `skills/` dan `commands/` memuat sejumlah skill (misalnya `caveman`, `caveman-commit`, `caveman-review`, `caveman-stats`, `caveman-compress`, `caveman-learn`, `caveman-explore`, `megacave`, `ultracave`) dan perintah terkait.
- **Autentikasi perangkat** — `@caveman-ai/device-auth` mengimplementasikan alur otorisasi perangkat (kode perangkat, *polling* token, dan konfirmasi penyerahan kredensial).

## Arsitektur

Struktur folder mencerminkan arsitektur berlapis berikut:

```
Agen pemrograman AI (aider, claude, codex, gemini, hermes, kilo,
                     openclaw, opencode, pi, qwen)
        │   hook / plugin / skill / MCP
        ▼
┌───────────────────────────────┐
│ CLI & installer (Node.js/TS)  │  installer/, packages/cli, agents/, skills/
└──────────────┬────────────────┘
               │ memanggil biner pendamping (Go)
 ┌─────────────┼───────────────┬───────────────┬──────────────┐
 ▼             ▼               ▼               ▼              ▼
caveman-proxy  caveman-engine  caveman-mcp     caveman-browse caveman-shrink
(proxy lokal)  (kompresi)      (server MCP)    (browser CDP)  (katalog tool)
        │            │
        └──── penyimpan pemulihan CCR (SQLite) ────┐
                                                   ▼
                                       cavemem (memori agen)
```

| Folder | Peran |
| --- | --- |
| `engine/` | Engine kompresi: pemampat (`compressors/`), penyimpan pemulihan (`ccr/`), `tokens`, `trim2`, `pixel`, `image`, `safety`, `contextwindow`, `evals`. |
| `proxy/` | Proxy lokal dan gateway: penyedia (`anthropic`, `azureopenai`, `bedrock`, `gemini`, `openai`, `openaicompat`, `vertex`) serta modul internal (`gateway`, `middleware`, `store`, `translate`, `nativehook`, `nativeruntime`, dll.). |
| `mcp/` | Server MCP `caveman-mcp` dan `codemode`. |
| `browse/` | Pengemudi browser `caveman-browse`. |
| `shrink/` | Pemampat katalog tool `caveman-shrink`. |
| `mem/` | Memori agen `cavemem` (Go) beserta klien `js/` dan `py/`. |
| `packages/` | `cli`, `device-auth`, `middleware`, `pi-extension`, `sdk`, `shared`, `subagent-tax`. |
| `installer/` | Skrip dan pustaka installer multi-agen. |
| `agents/`, `skills/`, `commands/` | Profil agen, skill, dan perintah. |
| `extension/` | Ekstensi browser. |
| `integrations/` | Resep integrasi (mis. `anthropic-py`, `anthropic-ts`, `crewai`, `curl`, `google-genai`, `langchain`, `litellm`, `openai-agents`, `openai-py`, `openai-ts`, `pydantic-ai`, `vercel-ai-sdk`). |
| `deploy/` | Berkas deployment (Docker Compose, Kubernetes, AWS ECS). |
| `supabase/` | Fungsi dan migrasi telemetri. |
| `evals/` | Skrip evaluasi dan prompt (`en`, `es`, `fr`, `pt`). |

## Prasyarat

Prasyarat yang dapat dipastikan dari metadata paket:

| Komponen | Persyaratan |
| --- | --- |
| Installer (`caveman-installer`) | Node.js `>=18` |
| `caveman-mcp`, `caveman-browse`, `caveman-shrink`, `cavemem` (klien JS) | Node.js `>=18` |
| `subagent-tax` | Node.js `>=18.17` |
| `@caveman-ai/cli`, `@caveman-ai/pi`, `@caveman-ai/device-auth` | Node.js `>=22.13` |
| `@caveman-ai/sdk` (TypeScript) | Node.js `>=22.12` |
| `caveman-sdk` (Python) | Python `>=3.11`, tanpa dependensi |
| Membangun biner Go dari sumber | Go `1.26.11` (sesuai `go.mod`) |
| Manajer paket monorepo | `pnpm@10.14.0` (field `packageManager`) |
| `caveman-browse` | Chrome/Chromium; lokasinya dapat diatur lewat `CAVEMAN_BROWSE_CHROME` atau endpoint CDP lewat `CAVEMAN_BROWSE_CDP` |

Sistem operasi: kode sumber memuat implementasi untuk Linux, Unix/POSIX, dan Windows, serta skrip instalasi `install.sh` dan `install.ps1`. Daftar sistem operasi yang resmi didukung **tidak dapat dipastikan dari kode sumber**.

## Instalasi

Repositori menyediakan `install.sh`, `install.ps1`, dan `INSTALL.md` di direktori akar. Isi berkas-berkas tersebut tidak termasuk dalam materi yang dianalisis, sehingga langkah instalasi resmi **tidak dapat dipastikan dari kode sumber**; rujuklah `INSTALL.md`.

Informasi yang dapat dipastikan dari metadata paket:

- Paket installer bernama `caveman-installer` (v5.1.0) dengan perintah `caveman-install` (`./installer/install.js`). Deskripsinya: *mendeteksi agen pemrograman AI Anda dan memasang caveman untuk masing-masing*.
- CLI dipublikasikan sebagai `@caveman-ai/cli` (v5.1.0) dengan perintah `caveman` dan `cave`. Biner pendamping (Go) dipasang terpisah; jalankan `caveman setup` untuk melihat status instalasinya.
- Biner `caveman-mcp`, `caveman-browse`, dan `caveman-shrink` dikemas sebagai paket npm masing-masing dengan peluncur (*launcher*) yang memasang biner.

Menginstal paket npm yang dipublikasikan dapat dilakukan dengan perintah npm standar (diturunkan dari nama paket pada metadata, bukan dari dokumentasi resmi):

```bash
npm install -g @caveman-ai/cli
```

### Instalasi dari sumber (pengembangan)

```bash
# Monorepo memakai pnpm (packageManager: pnpm@10.14.0)
pnpm install

# Membangun CLI (skrip "build" pada packages/cli)
cd packages/cli
npm run build

# Membangun engine untuk browser (WebAssembly), sesuai komentar di engine/cmd/caveman-wasm
GOOS=js GOARCH=wasm go build ./engine/cmd/caveman-wasm
```

## Cara Penggunaan

> Contoh di bawah hanya memuat perintah yang terlihat di kode sumber atau metadata paket.

### CLI `caveman`

Dari deskripsi paket `@caveman-ai/cli`, CLI membungkus agen pemrograman dengan kompresi konteks lokal yang dapat dipulihkan dan pengukuran yang jujur, misalnya:

```bash
caveman claude      # membungkus agen Claude Code dengan Caveman
caveman setup       # melihat status instalasi biner pendamping
```

Subperintah lain yang disebut dalam kode sumber (tanpa detail argumen): `caveman start` (menjalankan proxy lokal), `caveman wrap`, `caveman enable <agent>`, `caveman login` (dengan opsi `--gateway-url`), `caveman tools shrink`, dan `doctor`. Rincian lengkap perintah CLI **tidak dapat dipastikan dari kode sumber** yang tersedia, karena berkas utama CLI hanya sebagian terbaca.

Proxy lokal secara bawaan berjalan di `127.0.0.1:8787`. Target lalu lintas agen ditentukan dengan prioritas: variabel `CAVE_GATEWAY_URL` → gateway terkelola yang dipilih saat `login --gateway-url` → proxy lokal.

### `caveman-proxy`

```text
caveman-proxy               # menjalankan proxy (bawaan)
caveman-proxy serve         # menjalankan proxy
caveman-proxy stats         # ringkasan pengeluaran lokal (JSON); --recent N untuk baris terbaru
caveman-proxy trial         # analisis/laporan/ekspor data uji coba lokal
caveman-proxy usage         # import/link/refresh/unlink data penggunaan lokal
caveman-proxy learn         # scan/report/apply/applied/simulate profiler pengaturan lokal
caveman-proxy status
caveman-proxy version
```

Proxy membaca `caveman.yaml` dan membuka penyimpanan lokal di `~/.caveman/`.

### `caveman-engine`

```text
caveman-engine compress          # kompres stdin → stdout; laporan JSON di stderr
caveman-engine detect            # cetak jenis konten stdin
caveman-engine retrieve <h> [q]  # cetak byte asli untuk handle CCR; dengan query, hanya bagian paling relevan (BM25)
caveman-engine stats             # statistik kompresi agregat (JSON)
caveman-engine registry          # registri kapabilitas transformasi (JSON)
caveman-engine toon encode       # JSON → TOON (lossless)
caveman-engine toon decode       # TOON → JSON
caveman-engine pixel render      # teks → halaman PNG + metrik JSONL
caveman-engine pixel simulate    # request JSON → TransformInfo JSON
caveman-engine evals run [--fixtures DIR]
caveman-engine version [--json]
```

Contoh:

```bash
cat output-panjang.log | caveman-engine compress > output-terkompresi.txt
```

Ukuran maksimum stdin: 64 MiB. Angka token adalah estimasi lokal.

### `caveman-mcp`

Server MCP lewat stdio; host MCP (mis. Claude Code atau Cursor) menjalankannya dan berkomunikasi lewat JSON-RPC pada stdin/stdout (log hanya ke stderr).

```text
caveman-mcp                  # server MCP (bawaan)
caveman-mcp codemode         # mode codemode
caveman-mcp tools            # tool terstruktur (repo, pr, browse opsional, caveman_retrieve)
caveman-mcp version [--json]
```

Secara bawaan server membuka penyimpan pemulihan CCR bersama (`CAVEMAN_CCR_DB`, atau `~/.caveman/ccr.db`). Setel `CAVEMAN_MCP_EPHEMERAL=1` untuk penyimpan sementara di memori tanpa menyentuh disk.

### `caveman-browse`

```text
caveman-browse                          # server MCP browser
caveman-browse snapshot                 # snapshot aksesibilitas terkompresi
caveman-browse act <uid> <action> [text]
caveman-browse eval <expression>
caveman-browse recover <handle> [query]
caveman-browse close
caveman-browse version [--json]
```

### `caveman-shrink`

```text
caveman-shrink               # kompres katalog tool dari stdin → stdout; laporan JSON di stderr
caveman-shrink shrink        # sama seperti di atas (eksplisit)
caveman-shrink lint FILE     # pengurangan token per tool (perkiraan)
caveman-shrink recover HANDLE
caveman-shrink version [--json]
```

Jalur kompresi bersifat *fail-open*: bila terjadi masalah, byte asli diteruskan tanpa perubahan. Ukuran maksimum stdin: 32 MiB.

### `cavemem` (memori agen)

```text
cavemem [mcp]                        # server MCP lewat stdio (bawaan)
cavemem remember <text>|--stdin      # simpan memori; mencetak JSON {id,...}
cavemem recall <query> [limit] [token_budget]   # budget 0 = tanpa batas
cavemem supersede <id> <text>|--stdin # ganti memori, riwayat dipertahankan
cavemem history <id>                 # versi memori dari yang terlama
cavemem forget <id>                  # hapus memori; mencetak {forgotten:bool}
cavemem recover <handle>             # tulis byte asli untuk hasil recall
cavemem version [--json]
```

Server MCP-nya menyediakan tool `cavemem_remember`, `cavemem_recall`, `cavemem_supersede`, `cavemem_history`, dan `cavemem_forget`. Kode keluar `65` berarti memori ditolak karena terlalu besar.

### Autentikasi perangkat (`@caveman-ai/device-auth`)

Pustaka TypeScript yang mengekspor `runCavemanDeviceFlow`, `DeviceAuthError`, dan `nextDevicePollIntervalMs`. Alur: meminta kode perangkat (`/api/v1/auth/device/code`), melakukan *polling* token (`/api/v1/auth/device/token`) sambil menghormati `slow_down` dan `Retry-After`, lalu mengonfirmasi penyerahan kredensial (`/api/v1/auth/device/ack`).

### Ekstensi Pi (`@caveman-ai/pi`)

Menyediakan satu tool yang terlihat oleh model, `caveman_retrieve`, jembatan siklus hidup ke runtime native Caveman, routing penyedia terjaga ke proxy lokal, injeksi Core yang stabil per byte, dan pengecilan output tool. Tool Code-Mode tambahan hanya aktif bila `CAVEMAN_PI_CODEMODE=1`; `CAVEMAN_PI_DEBUG=1` mencetak jejak diagnostik ke stderr.

### Engine untuk browser (WebAssembly)

`caveman-wasm` mendaftarkan fungsi global JavaScript `cavemanCompress`, `cavemanDetect`, dan `cavemanRetrieve` dengan penyimpan CCR di memori.

## Konfigurasi (Variabel Lingkungan)

| Variabel | Fungsi |
| --- | --- |
| `CAVEMAN_HOME` | Direktori data Caveman (bawaan `~/.caveman`). |
| `CAVEMAN_CCR_DB` | Lokasi penyimpan pemulihan CCR (bawaan `~/.caveman/ccr.db`). |
| `CAVEMAN_MCP_EPHEMERAL=1` | `caveman-mcp` memakai penyimpan di memori. |
| `CAVEMAN_BROWSE_EPHEMERAL=1` | `caveman-browse` memakai penyimpan di memori. |
| `CAVEMAN_BROWSE_CDP` | Endpoint CDP browser yang sudah berjalan. |
| `CAVEMAN_BROWSE_CHROME` | Jalur biner Chrome. |
| `CAVEMAN_BROWSE_USER_DATA_DIR` | Direktori profil browser. |
| `CAVEMAN_BROWSE_HEADFUL=1` | Menjalankan browser dengan tampilan (bawaan: headless). |
| `CAVEMAN_BROWSE_PORT` | Port untuk `caveman-browse`. |
| `CAVE_GATEWAY_URL` | Menentukan target lalu lintas agen (gateway). |
| `CAVEMAN_MODE` | Mode proxy: `record` (bawaan), `compress`, atau `pixel`. |
| `CAVEMAN_MIDDLEWARE_MODE` | Mode middleware framework; bawaan mengikuti `CAVEMAN_MODE`. |
| `CAVEMAN_AUTH_TOKEN` | Token masuk untuk proxy (wajib pada `docker-compose.yml`). |
| `CAVEMAN_PI_CODEMODE`, `CAVEMAN_PI_DEBUG` | Opsi ekstensi Pi. |

Variabel lain yang muncul di kode sumber tanpa dokumentasi lengkap: `CAVEMAN_LISTEN`, `CAVEMAN_CONFIG`, `CAVEMAN_CACHE_WARM`, `CAVEMAN_NATIVE_IDLE_TIMEOUT`, `CAVEMAN_PROXY_OWNER`, `CAVEMAN_RECOVERY`, `CAVE_PIXEL_DENSITY`.

## Deployment Proxy

Folder `deploy/` memuat `docker-compose.yml`, `kubernetes.yaml`, `kubernetes-ha.yaml`, dan `aws-ecs-task-definition.json`. Hanya `docker-compose.yml` yang isinya tersedia untuk dianalisis.

Ringkasan konfigurasi Docker Compose:

- Layanan `caveman-proxy` memakai image `ghcr.io/juliusbrussee/caveman-proxy:bin-v2.1.0` (dipatok dengan digest) dan membuka port `8787`. Alternatifnya, bangun dari klon dengan `docker compose build`.
- Konfigurasi ditaruh di `deploy/.env`. `CAVEMAN_AUTH_TOKEN` **wajib** diisi (Compose menolak berjalan bila kosong); contoh pembuatan: `openssl rand -hex 32`. Klien mengirimnya lewat header `x-cave-api-key` atau `Authorization: Bearer`.
- Kunci penyedia dapat diisi lewat `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, atau `AWS_*`.
- Data (penyimpan pengeluaran SQLite, CCR, `proxy.log`, status runtime) berada pada volume `/data`. Volume bernama mewarisi kepemilikan uid `65532`; bila memakai *bind mount*, ubah kepemilikan direktori host ke `65532`.
- Profil opsional `postgres` (`docker compose --profile postgres up -d`) memakai `postgres:17-alpine`; perlu `CAVEMAN_POSTGRES_PASSWORD` dan `CAVEMAN_MIDDLEWARE_DATABASE_URL`.
- Image berbasis *distroless* (tanpa shell), sehingga tidak ada *healthcheck* di dalam kontainer. Periksa `GET http://localhost:8787/health/ready` dari host.

```bash
cd deploy
echo "CAVEMAN_AUTH_TOKEN=$(openssl rand -hex 32)" > .env
docker compose up -d
```

## Metadata Paket

| Paket | Versi | Lisensi | Keterangan |
| --- | --- | --- | --- |
| `caveman-installer` (akar) | 5.1.0 | Apache-2.0 | Installer; bin `caveman-install`; dependensi `@caveman-ai/cli ^5.0.0` |
| `@caveman-ai/cli` | 5.1.0 | Apache-2.0 | CLI `caveman` / `cave`; Node `>=22.13` |
| `caveman-mcp` | 2.0.0 | Apache-2.0 | Server MCP kompresi/retrieve/stats |
| `caveman-browse` | 2.0.0 | Apache-2.0 | Pengemudi browser |
| `caveman-shrink` | 2.0.0 | Apache-2.0 | Pemampat katalog tool |
| `cavemem` (JS) | 1.0.0 | Apache-2.0 | Klien tipis atas biner `cavemem` |
| `@caveman-ai/sdk` | 1.2.0 | Apache-2.0 | SDK TypeScript, tanpa dependensi; ekspor `.` dan `./middleware` |
| `caveman-sdk` (Python) | 1.2.0 | Apache-2.0 | SDK Python (`import caveman_cloud`), Python `>=3.11`, tanpa dependensi |
| `@caveman-ai/pi` | 0.4.0 | Apache-2.0 | Ekstensi agen Pi |
| `@caveman-ai/device-auth` | 0.1.0 | Apache-2.0 | Klien otorisasi perangkat |
| `subagent-tax` | 0.1.0 | Apache-2.0 | Mengukur ukuran prefix per panggilan tiap harness; bin `subagent-tax` |
| `caveman-browser-extension` | 1.3.0 | Tidak dapat dipastikan | Privat; uji dengan Playwright `1.64.1` |
| `caveman-opencode-plugin` | 0.1.0 | Tidak dapat dipastikan | Privat; plugin opencode |

Modul Go: `github.com/JuliusBrussee/caveman` (Go `1.26.11`).

Dependensi Go langsung (`go.mod`): `github.com/Microsoft/go-winio v0.6.2`, `github.com/chromedp/cdproto`, `github.com/chromedp/chromedp v0.16.0`, `github.com/go-json-experiment/json`, `github.com/jackc/pgx/v5 v5.11.0`, `github.com/klauspost/compress v1.20.3`, `github.com/smacker/go-tree-sitter`, `github.com/tiktoken-go/tokenizer v0.8.1`, `golang.org/x/net v0.62.0`, `golang.org/x/sys v0.49.0`, `gopkg.in/yaml.v3 v3.0.1`, `modernc.org/quickjs v0.27.0`, `modernc.org/sqlite v1.59.0`.

Dependensi pengembangan `@caveman-ai/cli`: `@clack/prompts 1.8.1`, `@types/node 24.19.2`, `esbuild 0.28.2`, `typescript 5.9.3`.

## Struktur Repositori

Ringkasan direktori tingkat atas:

```
.blocks/            skrip pemeriksaan sinyal CLI dan smoke test rilis
.claude-plugin/     marketplace.json, plugin.json
.codex/ .codex-plugin/ .cursor-plugin/   integrasi Codex dan Cursor
agents/             profil agen, delegasi, skrip kompilasi
browse/             caveman-browse (Go)
commands/           definisi perintah (.toml/.md)
deploy/             Docker Compose, Kubernetes, AWS ECS
engine/             engine kompresi (Go)
evals/              evaluasi dan snapshot
extension/          ekstensi browser
hooks/              hooks-cursor.json
installer/          installer multi-agen
integrations/       resep integrasi
mcp/                caveman-mcp (Go)
mem/                cavemem (Go, JS, Python)
packages/           cli, device-auth, middleware, pi-extension, sdk, shared, subagent-tax
plugins/            plugin caveman
proxy/              caveman-proxy (Go)
scripts/            skrip build rilis, instal lokal, uji kompatibilitas Windows
shared/             platform dan provider-catalog
shrink/             caveman-shrink (Go)
skills/             kumpulan skill
src/                hooks, rules, plugin opencode, tools
supabase/           fungsi dan migrasi telemetri
```

## Pengembangan dan Pengujian

Skrip pengujian yang terdefinisi pada metadata paket:

```bash
# Akar (installer dan hooks)
npm test                 # node --test pada tests/installer dan tests/hooks
npm run test:windows     # node scripts/test-windows-compat.mjs

# packages/cli
npm run build            # membangun CLI (menghasilkan registri, tsc, bundel)
npm run lint             # tsc --noEmit
npm test                 # build lalu uji runtime
npm run test:fast        # subset uji yang lebih cepat

# SDK TypeScript
npm test                 # build, uji tipe, uji runtime

# Ekstensi browser
npm run setup:browser    # playwright install chromium
npm test
npm run test:browser
npm run test:firefox
npm run package
```

Folder `engine/`, `proxy/`, `mcp/`, `mem/`, `browse/`, dan `shrink/` memuat banyak berkas `*_test.go`, sehingga pengujian Go dapat dijalankan dengan perangkat standar Go (`go test`); perintah ini tidak dinyatakan secara eksplisit dalam materi.

## Kontribusi

Repositori menyertakan `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, dan `SECURITY.md`. Isinya tidak termasuk dalam materi yang dianalisis, sehingga panduan kontribusi rinci **tidak dapat dipastikan dari kode sumber**; silakan baca berkas-berkas tersebut. Laporan masalah (*issue*) dapat diajukan di <https://github.com/JuliusBrussee/caveman/issues>. Sebagai catatan, engine meminta pelaporan bug beserta perintah yang dijalankan bila terjadi kesalahan internal.

## Lisensi

Metadata paket menyatakan lisensi **Apache-2.0**. Direktori akar memuat `LICENSE`, `LICENSE-MIT`, `LICENSING.md`, `NOTICE`, dan `TRADEMARKS.md`; beberapa subproyek (`mcp/`, `shrink/`) juga memuat `LICENSE.launcher` dan `BINARY_LICENSE.md`. Rincian pembagian lisensi per komponen **tidak dapat dipastikan dari kode sumber**; lihat `LICENSING.md`.

## Penulis dan Kontak

- Penulis: Julius Brussee
- Beranda proyek: <https://github.com/JuliusBrussee/caveman>
- Situs: <https://getcaveman.dev>, <https://caveman.so>
- Dokumentasi SDK: <https://docs.caveman.so/docs/sdk/typescript>, <https://docs.caveman.so/docs/sdk/python>
- Pelacak masalah: <https://github.com/JuliusBrussee/caveman/issues>