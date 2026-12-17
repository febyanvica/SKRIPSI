# Ollama

Ollama adalah perangkat lunak open source berbahasa Go (`module github.com/ollama/ollama`) yang menjalankan server inferensi model bahasa dan menyediakan antarmuka baris perintah (CLI), klien/tipe API, serta aplikasi desktop (Windows dan macOS). Server memuat model melalui *runner* `llama-server` (llama.cpp) atau runner MLX, dengan dukungan backend CPU, CUDA, ROCm, Vulkan, JetPack, dan MLX.

> Dokumen ini disusun hanya dari struktur folder, `go.mod`, `Dockerfile`, `AGENTS.md`, `SECURITY.md`, `package.json`, dan cuplikan kode sumber yang tersedia. Hal yang tidak dapat dipastikan ditandai sebagai "Tidak dapat dipastikan dari kode sumber".

## Daftar Isi

- [Fitur](#fitur)
- [Persyaratan](#persyaratan)
- [Build dari Sumber](#build-dari-sumber)
- [Menjalankan Server](#menjalankan-server)
- [Docker](#docker)
- [Konfigurasi](#konfigurasi)
- [CLI dan Modelfile](#cli-dan-modelfile)
- [API](#api)
- [Aplikasi Desktop](#aplikasi-desktop)
- [Struktur Repositori](#struktur-repositori)
- [Dependensi Utama](#dependensi-utama)
- [Pengujian](#pengujian)
- [Keamanan](#keamanan)
- [Kontribusi](#kontribusi)
- [Lisensi](#lisensi)
- [Informasi yang Tidak Dapat Dipastikan](#informasi-yang-tidak-dapat-dipastikan)

## Fitur

Fitur berikut terlihat langsung dari kode sumber atau struktur folder:

- **Server inferensi** yang dijalankan dengan `ollama serve` (lihat `AGENTS.md` dan `CMD ["serve"]` pada `Dockerfile`).
- **Backend komputasi**: CPU, CUDA v12, CUDA v13, ROCm v7.2, Vulkan, NVIDIA JetPack 6, dan MLX (CUDA v13 pada Dockerfile; Metal pada macOS).
- **Chat dan generate**: tipe `GenerateRequest` dan `ChatRequest` mendukung `format` (keluaran terstruktur), `keep_alive`, `images`, `options`, `think`, `truncate`, `shift`, `logprobs`, dan `top_logprobs`.
- **Pemanggilan alat (tool calling)**: `ChatRequest.Tools`, `Message.ToolCalls`, `ToolName`, dan `ToolCallID`.
- **Mode berpikir (thinking)**: field `Think` pada permintaan dan `Thinking` pada pesan; CLI memperingatkan jika model tidak mendukung keluaran thinking.
- **Masukan multimodal**: gambar (`Images`) serta deteksi audio WAV/MP3 dan gambar pada `llm/media.go`.
- **Pembuatan model dari Modelfile**, termasuk impor *safetensors* dengan kuantisasi saat pembuatan (`--quantize`) dan model *draft* (`DRAFT`).
- **Migrasi kompatibilitas model** (paket `compatmigrate`) untuk sejumlah arsitektur, berdasarkan nama file, antara lain gemma3, gemma3n, gemma4, llama3, llama4, qwen25vl, qwen3vl, qwen35, gptoss, olmo3, dan nemotron3.
- **Parser dan renderer prompt per model** (`model/parsers`, `model/renderers`) serta kumpulan template chat (`template/*.gotmpl`).
- **Middleware kompatibilitas** untuk format OpenAI dan Anthropic (`middleware/openai.go`, `middleware/anthropic.go`, paket `openai` dan `anthropic`).
- **Penemuan perangkat GPU/CPU** (paket `discover`: AMD, Vulkan, kompatibilitas CUDA, memori host).
- **Integrasi peluncuran alat pihak ketiga** (paket `cmd/launch`), berdasarkan nama file: claude, claude desktop, cline, codex, copilot, droid, hermes, kimi, opencode, openclaw, pi, qwen, vscode, dan lainnya. Nama sub-perintah yang tepat tidak dapat dipastikan dari kode sumber.
- **Aplikasi desktop** dengan UI web (React), ikon baki sistem Windows, pembaruan otomatis, dan penyimpanan lokal SQLite.
- **Autentikasi** berbasis kunci ed25519 yang disimpan di `~/.ollama/id_ed25519`.

## Persyaratan

| Kebutuhan | Keterangan |
|---|---|
| Go | `go 1.26.11` (menurut `go.mod`) |
| CMake | Dipakai untuk build penuh (`cmake -B build .`); Dockerfile memakai CMake 3.31.2 dan Ninja 1.12.1 |
| Compiler C/C++ | CGO diaktifkan pada build Docker (`CGO_ENABLED=1`) |
| Node.js/npm | Diperlukan untuk membangun UI aplikasi desktop (`app/ui/app`) |

Prasyarat rinci, catatan platform, dan backend GPU dijelaskan di `docs/development.md` menurut `AGENTS.md`. Isi berkas tersebut tidak termasuk dalam materi yang tersedia.

## Build dari Sumber

Build penuh dari root repositori (sesuai `AGENTS.md`):

```sh
cmake -B build .
cmake --build build --parallel 8
./ollama serve
```

Iterasi cepat khusus Go terhadap payload native yang sudah ada:

```sh
go build .
go run . serve
```

Titik masuk program ada di `main.go`, yang menjalankan `cmd.NewCLI()` berbasis [cobra](https://github.com/spf13/cobra).

### Pustaka runtime (`lib/ollama`)

Runner dan pustaka GPU dicari relatif terhadap executable (lihat `ml/path.go`). Urutan kandidat pada Linux: `../lib/ollama`, lalu `lib/ollama`; pada macOS dan Windows: `lib/ollama`, lalu `../lib/ollama`. Selain itu dicari juga `build/lib/ollama` dan `dist/<os>-<arch>/lib/ollama` di sekitar executable dan direktori kerja. Pustaka khusus GPU berada di subdirektori backend seperti `cuda_v12`, `rocm_v7_2`, `vulkan`, dan `mlx_cuda_v13`.

### Variabel build

Variabel berikut muncul pada `Dockerfile`:

| Variabel / ARG | Nilai bawaan | Fungsi (menurut Dockerfile) |
|---|---|---|
| `FLAVOR` | `${TARGETARCH}` | Memilih tahap perakitan image |
| `ROCMVERSION` | `7.2.1` | Versi basis ROCm |
| `JETPACK6VERSION` | `r36.4.0` | Versi image JetPack 6 |
| `CMAKEVERSION` | `3.31.2` | Versi CMake |
| `NINJAVERSION` | `1.12.1` | Versi Ninja |
| `VULKANVERSION` | `1.4.321.1` | Versi Vulkan SDK |
| `CUDA12VERSION` | `12.8` | Versi CUDA 12 |
| `CUDA13VERSION` | `13.0` | Versi CUDA 13 |
| `OLLAMA_MLX_BUILD_JOBS` | kosong | Jumlah job build MLX |
| `OLLAMA_MLX_NVCC_THREADS` | `2` | Thread `nvcc` untuk MLX |
| `MLX_CUDA_RAM_MB` | kosong | Diteruskan sebagai `-DMLX_CUDA_RAM_MB` jika diisi |
| `OLLAMA_MLX_SOURCE`, `OLLAMA_MLX_C_SOURCE` | tidak diset | Menimpa sumber MLX / MLX-C dengan salinan lokal |

Versi komponen yang dikunci: `LLAMA_CPP_VERSION` dan `MLX_C_VERSION` ada sebagai berkas di root (isinya tidak tersedia dalam materi); `MLX_VERSION` berisi `6a4891e5bc7e26dbe992a552eeffc9f0e397e5e3`.

## Menjalankan Server

```sh
./ollama serve
```

Alamat bawaan yang terlihat pada image Docker adalah port `11434` (`OLLAMA_HOST=0.0.0.0:11434`). Nilai bawaan di luar Docker tidak dapat dipastikan dari kode sumber yang tersedia.

## Docker

`Dockerfile` bersifat *multi-stage* dan menghasilkan image akhir berbasis `ubuntu:24.04` dengan paket `ca-certificates`, `libvulkan1`, dan `libopenblas0`.

Tahap-tahap penting:

| Tahap | Keterangan |
|---|---|
| `llama-server-cpu` | `llama-server` dan varian `ggml-cpu` |
| `llama-server-cuda_v12`, `llama-server-cuda_v13` | Backend CUDA |
| `llama-server-rocm_v7_2` | Backend ROCm (berkas `gfx900`/`gfx906` pada pustaka rocblas dihapus) |
| `llama-server-vulkan` | Backend Vulkan |
| `jetpack-6` | Backend CUDA untuk JetPack 6 (arm64) |
| `mlx` | Backend MLX CUDA v13 |
| `build` | Kompilasi biner Go (`go build -trimpath -buildmode=pie`) dan berkas `GO_LICENSE` |
| `rocm`, `amd64`, `arm64`, `amd64-archive`, `arm64-archive`, `archive` | Tahap perakitan dan arsip |

Pengaturan pada image akhir:

```dockerfile
ENV OLLAMA_HOST=0.0.0.0:11434
ENV NVIDIA_DRIVER_CAPABILITIES=compute,utility
ENV NVIDIA_VISIBLE_DEVICES=all
EXPOSE 11434
ENTRYPOINT ["/bin/ollama"]
CMD ["serve"]
```

Untuk memakai salinan lokal MLX saat build, Dockerfile mendokumentasikan opsi berikut:

```sh
docker build --build-context local-mlx=../mlx --build-context local-mlx-c=../mlx-c
```

Perintah `docker build`/`docker run` lengkap (tag, flag GPU) tidak didokumentasikan dalam materi yang tersedia.

## Konfigurasi

Variabel lingkungan yang terlihat langsung di kode yang tersedia:

| Variabel | Keterangan |
|---|---|
| `OLLAMA_HOST` | Alamat dan port server (diset ke `0.0.0.0:11434` pada image Docker). Klien membacanya melalui paket `envconfig`. |
| `OLLAMA_CORS` | Bernilai boolean; dibaca oleh UI aplikasi desktop (`app/ui`). |
| `OLLAMA_DOT_COM_URL` | Menimpa URL `https://ollama.com` yang dipakai UI aplikasi. |

Paket `envconfig` memuat konfigurasi lainnya (misalnya `Host()`, `ConnectableHost()`, `CreateRemote()`), tetapi daftar lengkap variabelnya tidak dapat dipastikan dari kode sumber yang tersedia.

## CLI dan Modelfile

CLI dibangun dengan cobra dan TUI berbasis Bubble Tea (`cmd/tui`). Hal yang dapat dipastikan:

- `serve` menjalankan server.
- Pembuatan model membaca berkas bernama `Modelfile` secara bawaan. Jika berkas tidak ada, dipakai isi `FROM .`.
- Nama model divalidasi (`invalid model name`) sebelum proses dimulai.
- Flag pada handler pembuatan model: `--file`, `--quantize`, `--draft-quantize`, `--force`, dan `--combine`.
  - `--combine` membuat *manifest list* dan tidak dapat dipakai bersama `--quantize` atau `--file`.
  - `--quantize` hanya didukung untuk impor safetensors; model GGUF harus dikuantisasi sebelum diimpor.
  - `--force` hanya didukung untuk impor safetensors MLX lokal.
- Impor safetensors membutuhkan tepat satu sumber `FROM` dan paling banyak satu sumber `DRAFT`. Sumber `DRAFT` harus berupa direktori safetensors lokal.
- Jika server lokal, impor dilakukan dalam proses; jika tidak (atau `envconfig.CreateRemote()` aktif), berkas sumber diunggah ke server.
- Perintah `ADAPTER` (LoRA) tidak lagi didukung (`LoRA adapters are no longer supported`).
- Parameter `typical_p` tidak dapat diset sebagai parameter model; gunakan sebagai opsi permintaan.
- Pemilihan model interaktif memerlukan terminal interaktif; pada mode tanpa antarmuka gunakan `--model`.

Daftar lengkap sub-perintah dan flag tidak dapat dipastikan dari kode sumber karena `cmd/cmd.go` pada materi hanya tersedia sebagian.

## API

Paket `api` menyediakan klien dan tipe permintaan/respons. Klien dibuat dengan `api.ClientFromEnvironment()`. Metode yang terlihat di kode: `Generate`, `Chat`, `Show`, `Create`, dan `Heartbeat`.

Contoh penggunaan klien Go (berdasarkan tipe yang ada):

```go
client, err := api.ClientFromEnvironment()
if err != nil {
    return err
}

req := &api.ChatRequest{
    Model: "<nama-model>",
    Messages: []api.Message{
        {Role: "user", Content: "Halo"},
    },
}
```

Ringkasan tipe utama pada `api/types.go`:

| Tipe | Isi utama |
|---|---|
| `GenerateRequest` | `model`, `prompt`, `suffix`, `system`, `template`, `context`, `stream`, `raw`, `format`, `keep_alive`, `images`, `options`, `think`, `truncate`, `shift`, `logprobs`, `top_logprobs` |
| `ChatRequest` | `model`, `messages`, `stream`, `format`, `keep_alive`, `tools`, `options`, `think`, `truncate`, `shift`, `logprobs`, `top_logprobs` |
| `Message` | `role` (`system`, `user`, `assistant`), `content`, `thinking`, `images`, `tool_calls`, `tool_name`, `tool_call_id` |
| `Tool`, `ToolCall` | Definisi dan pemanggilan fungsi; argumen disimpan berurutan (`ToolCallFunctionArguments`) |
| `StatusError`, `AuthorizationError` | Galat HTTP dan galat otorisasi (`signin_url`) |

Catatan: `stream` bernilai `true` secara bawaan. `api/types.go` pada materi hanya tersedia sebagian, sehingga daftar lengkap tipe tidak dapat dipastikan.

Endpoint server inti (path rute `ollama serve`) tidak terlihat pada kode yang tersedia (`server/routes.go` tidak disertakan).

## Aplikasi Desktop

Folder `app/` berisi aplikasi desktop untuk Windows dan macOS (paket `app/ui` memakai build tag `windows || darwin`).

Komponen yang terlihat dari struktur folder:

- `app/ui` – server HTTP untuk UI chat, melayani aplikasi React dan memproksi sebagian endpoint ke server Ollama.
- `app/ui/app` – frontend React/Vite/TypeScript.
- `app/store` – penyimpanan lokal (SQLite, `schema.sql`).
- `app/tools` – alat browser, `web_fetch`, dan `web_search` beserta kebijakan URL dan cloud.
- `app/updater`, `app/wintray`, `app/webview`, `app/dialog`, `app/logrotate`.
- Skrip pemasang: `app/ollama.iss` (Windows) dan `scripts/build_darwin.sh`, `scripts/create-dmg.sh` (macOS).

Rute HTTP yang didefinisikan `app/ui/ui.go`:

| Metode | Path | Keterangan |
|---|---|---|
| GET | `/api/v1/chats` | Daftar chat |
| GET / POST / DELETE | `/api/v1/chat/{id}` | Ambil, kirim pesan, atau hapus chat |
| POST | `/api/v1/create-chat` | Buat chat baru |
| PUT | `/api/v1/chat/{id}/rename` | Ganti nama chat |
| GET | `/api/v1/inference-compute` | Informasi komputasi inferensi |
| POST | `/api/v1/model/upstream` | Terkait model upstream |
| GET / POST | `/api/v1/settings` | Pengaturan |
| GET / POST | `/api/v1/cloud` | Pengaturan cloud |
| GET | `/api/v1/models/cloud` | Daftar model cloud |
| GET | `/api/v1/integrations` | Status integrasi |
| GET | `/api/v1/integrations/{integration}/models` | Model per integrasi |

Rute berikut diteruskan (proxy) ke server Ollama: `GET /api/tags`, `POST /api/show`, `GET`/`HEAD /api/version`, `GET /api/status`, `POST /api/me`, `POST /api/signout`, dan `GET /api/experimental/model-recommendations`.

Event SSE yang dipakai UI: `chat`, `complete`, `loading`, `tool_result`, `thinking`, `tool_call`, dan `download`.

### Frontend (`app/ui/app`)

Skrip `package.json`:

| Skrip | Perintah |
|---|---|
| `dev` | `vite` |
| `build` | `tsc -b && vite build` |
| `lint` | `eslint .` |
| `preview` | `vite preview` |
| `prettier` / `prettier:check` | Format / cek format |
| `storybook` / `build-storybook` | Storybook pada port 6006 / build Storybook |
| `test` | `vitest` |
| `test:browser`, `test:ui`, `test:coverage` | Varian vitest |

Teknologi utama: React 19, Vite 6, TypeScript ~5.8, Tailwind CSS 4, TanStack Router dan React Query, serta klien `ollama` (^0.6.0).

Direktif `go:generate` pada `app/ui/ui.go`:

```text
tscriptify -package=github.com/ollama/ollama/app/ui/responses -target=./app/codegen/gotypes.gen.ts responses/types.go
npm --prefix ./app run build
```

## Struktur Repositori

| Folder | Keterangan (berdasarkan nama dan isi yang terlihat) |
|---|---|
| `api/` | Klien dan tipe permintaan/respons API |
| `anthropic/`, `openai/` | Tipe dan konversi untuk format kompatibel Anthropic dan OpenAI |
| `app/` | Aplikasi desktop (Windows/macOS) |
| `auth/` | Kunci ed25519, nonce, dan penandatanganan |
| `cmake/`, `CMakeLists.txt`, `CMakePresets.json` | Sistem build native |
| `cmd/` | CLI, TUI (`cmd/tui`), integrasi peluncuran (`cmd/launch`), konfigurasi, dan benchmark (`cmd/bench`) |
| `compatmigrate/` | Migrasi kompatibilitas model |
| `create/` | Pipeline pembuatan/impor model (safetensors, kuantisasi, verifikasi) |
| `decision/` | Logika model keputusan/penilaian |
| `discover/` | Penemuan GPU/CPU dan memori |
| `envconfig/` | Konfigurasi lingkungan |
| `format/` | Pemformatan byte dan waktu |
| `fs/gguf`, `fs/safetensors` | Pembaca GGUF dan safetensors |
| `harmony/` | Parser Harmony |
| `integration/` | Tes integrasi |
| `internal/` | Paket internal (cloud, modelref, onboarding, orderedmap, proxy, dan lainnya) |
| `llama/` | Patch kompatibilitas llama.cpp dan konfigurasi CMake `llama-server` |
| `llm/` | Pengelolaan proses `llama-server`, grammar GBNF, media, dan penilaian |
| `logutil/` | Utilitas log |
| `manifest/` | Manifest dan layer model |
| `middleware/` | Middleware OpenAI, Anthropic, thinking, dan web search |
| `ml/` | Informasi perangkat dan pencarian path `lib/ollama` |
| `mlx/` | Pembungkus Go untuk MLX C API |
| `mlxrunner/` | Runner MLX: cache, tokenizer, arsitektur model, scheduler, dekoding spekulatif |
| `model/` | Parser dan renderer per keluarga model |
| `parser/` | Parser Modelfile |
| `progress/`, `readline/` | Progres terminal dan input baris |
| `scripts/` | Skrip build dan pemasangan (`install.sh`, `install.ps1`, `build_*.sh`) |
| `server/` | Server HTTP, penjadwal (`sched.go`), unduh/unggah model, dan rute |
| `template/` | Template chat (`.gotmpl`) |
| `thinking/`, `tools/` | Parser thinking dan tool call |
| `transfer/` | Transfer unduh/unggah |
| `types/` | Tipe bersama (nama model, kapabilitas, `syncmap`, dll.) |
| `version/` | Informasi versi |

### Paket `mlx`

Membungkus MLX C API melalui cgo. Menurut komentar paket, MLX menyimpan stream dan state backend pada thread-local, sehingga semua pemanggilan harus berasal dari satu goroutine yang dikunci ke satu thread OS (lihat `mlx/mlxthread`). Binding dibangkitkan dengan:

```go
//go:generate go run generator/main.go -output=. ./include/mlx/c/*.h
```

Fungsi yang terlihat mencakup `Version`, `Eval`, `AsyncEval`, `MetalIsAvailable`, `CUDAIsAvailable`, pemuatan/penyimpanan safetensors, serta operasi fused seperti `GELU`, `SiLU`, `SwiGLU`, dan `GeGLU`.

## Dependensi Utama

Dari `go.mod` (daftar tidak lengkap, tanpa dependensi *indirect*):

| Kegunaan | Modul |
|---|---|
| CLI | `github.com/spf13/cobra` v1.7.0 |
| HTTP server | `github.com/gin-gonic/gin` v1.12.0, `github.com/gin-contrib/cors` v1.7.9 |
| TUI | `github.com/charmbracelet/bubbletea` v1.3.10, `github.com/charmbracelet/lipgloss` v1.1.0 |
| Database | `github.com/mattn/go-sqlite3` v1.14.52 |
| Parsing kode | `github.com/tree-sitter/go-tree-sitter` v0.25.0, `github.com/tree-sitter/tree-sitter-cpp` v0.23.4 |
| Format angka | `github.com/x448/float16` v0.8.4, `github.com/d4l3k/go-bfloat16` |
| PDF | `github.com/ledongthuc/pdf` |
| Lainnya | `github.com/google/uuid`, `github.com/klauspost/compress`, `github.com/pelletier/go-toml/v2`, `github.com/olekukonko/tablewriter`, `golang.org/x/crypto`, `golang.org/x/sync` |
| Pengujian | `github.com/stretchr/testify`, `github.com/google/go-cmp` |

## Pengujian

Repositori memiliki banyak berkas `*_test.go` di hampir semua paket, serta tes integrasi di folder `integration/` (misalnya `api_test.go`, `embed_test.go`, `vision_test.go`, `tools_test.go`, dan `structured_output_test.go`). Tes frontend dijalankan lewat skrip `npm test` di `app/ui/app`.

Perintah dan prasyarat resmi untuk menjalankan tes Go tidak dapat dipastikan dari kode sumber yang tersedia.

## Keamanan

Menurut `SECURITY.md`:

- Jangan membuka *issue* publik untuk kerentanan. Buat laporan melalui [GitHub Security Advisories](https://github.com/ollama/ollama/security/advisories/new).
- Sertakan deskripsi kerentanan, langkah reproduksi, penilaian dampak, dan kemungkinan mitigasi.
- Praktik yang disarankan: memperbarui Ollama secara berkala, mengamankan akses ke instans yang di-host, dan memantau aktivitas yang tidak biasa.
- Kontak untuk pertanyaan keamanan lain: hello@ollama.com.

## Kontribusi

Repositori memiliki berkas `CONTRIBUTING.md`, tetapi isinya tidak termasuk dalam materi yang tersedia. Instruksi untuk agen/pengembang ada di `AGENTS.md`, dan `CLAUDE.md` merujuk ke berkas tersebut.

## Lisensi

Proyek ini dirilis di bawah [Lisensi MIT](LICENSE). Hak cipta (c) Ollama.

## Informasi yang Tidak Dapat Dipastikan

Hal-hal berikut tidak dapat dipastikan dari kode sumber yang tersedia:

- Cara pemasangan biner resmi (isi `scripts/install.sh` dan `scripts/install.ps1` tidak tersedia).
- Daftar lengkap sub-perintah CLI beserta flag-nya (`cmd/cmd.go` terpotong).
- Daftar lengkap endpoint server inti dan variabel lingkungan `envconfig`.
- Daftar model yang didukung dan cara mengunduhnya.
- Perintah resmi untuk menjalankan tes Go dan isi `docs/development.md`.
- Versi rilis proyek (`version/version.go` tidak disertakan).