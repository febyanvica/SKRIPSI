# Ollama

Ollama adalah proyek perangkat lunak open source berbasis Go yang menyediakan server dan antarmuka untuk menjalankan model bahasa besar (LLM) secara lokal. Repositori ini mencakup binary utama `ollama`, server HTTP, CLI, aplikasi desktop (Windows/macOS), serta integrasi native untuk backend inferensi seperti llama.cpp dan MLX.

## Deskripsi Proyek

Berdasarkan struktur folder dan kode sumber, repositori `ollama` berisi:

- **Binary utama** (`main.go`) yang menjalankan CLI berbasis [Cobra](https://github.com/spf13/cobra) melalui `cmd.NewCLI()`.
- **Server HTTP** (`server/`) dengan rute API, penjadwalan model, pembuatan model, unduhan, dan proxy cloud.
- **API client dan tipe** (`api/`) untuk request `Generate`, `Chat`, `Show`, `Create`, dan lainnya.
- **Dukungan backend inferensi** melalui `llm/` (llama.cpp) dan `mlx/` / `mlxrunner/` (MLX untuk Apple Silicon dan CUDA).
- **Aplikasi desktop** (`app/`) dengan UI React (`app/ui/app/package.json`) dan jembatan webview native (`app/webview/`).
- **CLI launcher integrasi** (`cmd/launch/`) untuk Claude, Codex, Copilot, Cline, OpenCode, dan lainnya.
- **Dukungan multimodal**: gambar dan audio dideteksi melalui `llm/media.go` (`DetectMediaKind`, `AudioFormat`).
- **Format model**: GGUF (`fs/gguf/`) dan safetensors (`fs/safetensors/`).
- **Template prompt** (`template/`) dalam format Go template (`.gotmpl`) untuk berbagai keluarga model.
- **Grammar terbatas** (`llm/gbnf.go`) untuk output terstruktur dan parsing thinking.
- **Build lintas platform**: CMake (`CMakeLists.txt`, `cmake/`), Docker multi-stage (`Dockerfile`), serta skrip build di `scripts/`.

## Instalasi

### Prasyarat build

Dari `go.mod`:
- Go **1.26.11**

Dari `AGENTS.md`:
- Build penuh dari root repositori menggunakan CMake:

```sh
cmake -B build .
cmake --build build --parallel 8
./ollama serve
```

- Iterasi cepat hanya-Go terhadap payload native yang sudah ada:

```sh
go build .
go run . serve
```

`AGENTS.md` menyebut `docs/development.md` untuk prasyarat, catatan platform, backend GPU, dan alur pengembangan lengkap — namun file tersebut tidak disertakan dalam materi yang diberikan, sehingga isinya **tidak dapat dipastikan dari kode sumber**.

### Build Docker

`Dockerfile` mendefinisikan image runtime berbasis `ubuntu:24.04` dengan:

- `ENTRYPOINT ["/bin/ollama"]`
- `CMD ["serve"]`
- `EXPOSE 11434`
- `ENV OLLAMA_HOST=0.0.0.0:11434`

Dependensi runtime yang dipasang: `ca-certificates`, `libvulkan1`, `libopenblas0`.

### Skrip instalasi

Tersedia `scripts/install.sh` dan `scripts/install.ps1` di struktur folder. Perilaku detailnya **tidak dapat dipastikan dari kode sumber** karena isi file tidak disertakan.

## Cara Penggunaan

### Menjalankan server

```sh
ollama serve
```

Perintah ini tersedia dari `AGENTS.md` dan `CMD ["serve"]` pada Dockerfile. Port default yang diekspos Docker adalah `11434`.

### Build dan jalankan langsung

```sh
go build .
go run . serve
```

### Penggunaan API

Tipe request tersedia di `api/types.go`, antara lain:

- `GenerateRequest` — field `Model`, `Prompt`, `Suffix`, `System`, `Template`, `Context`, `Stream`, `Raw`, `Format`, `KeepAlive`, `Images`, `Options`, `Think`, `Truncate`, `Shift`, `Logprobs`, `TopLogprobs`.
- `ChatRequest` — field `Model`, `Messages`, `Stream`, `Format`, `KeepAlive`, `Tools`, `Options`, `Think`, `Truncate`, `Shift`, `Logprobs`, `TopLogprobs`.
- `Message` — field `Role`, `Content`, `Thinking`, `Images`, `ToolCalls`, `ToolName`, `ToolCallID`.

Contoh pemanggilan client Go (berdasarkan tipe di `api/`):

```go
client, err := api.ClientFromEnvironment()
// gunakan client.Generate / client.Chat dengan api.GenerateRequest / api.ChatRequest
```

Detail signature fungsi client **tidak dapat dipastikan sepenuhnya** karena hanya sebagian `api/client.go` yang tersedia; yang terlihat adalah pemakaian `client.Create`, `client.Show`, dan `client.Heartbeat` di `cmd/cmd.go`.

### Pembuatan model

Dari `cmd/cmd.go`, `CreateHandler` mendukung:

- `--combine` untuk membuat manifest list (tidak dapat digabung dengan `--quantize` atau `--file`).
- `--quantize` dan `--draft-quantize`.
- `--force` (hanya untuk impor safetensors MLX lokal).
- Modelfile default bernama `Modelfile`; jika tidak ada, digunakan `FROM .`.
- Impor safetensors memerlukan tepat satu `FROM` dan paling banyak satu `DRAFT`.
- Perintah `adapter` (LoRA) dan parameter `typical_p` ditolak dengan error.

### Integrasi launcher

Dari `cmd/launch/` dan `app/ui/ui.go`, tersedia integrasi untuk:

`claude`, `codex`, `openclaw`, `opencode`, `hermes`, `hermes-desktop`, `droid`, `pi`, `cline`, serta `claude-desktop`.

Perintah yang ditampilkan UI untuk integrasi: `ollama launch <nama-integrasi>`.

## Fitur Utama

Berdasarkan kode sumber yang tersedia:

- Server HTTP dengan routing di `server/routes.go` dan `app/ui/ui.go`.
- Dukungan backend **CUDA** (`cuda_v12`, `cuda_v13`), **ROCm** (`rocm_v7_2`), **Vulkan**, **Metal/MLX** (`mlx_cuda_v13`), dan **CPU** — terlihat pada stage Dockerfile dan `ml/device.go`.
- Deteksi perangkat GPU dan pemilihan library melalui `discover/` dan `ml/device.go`.
- Dukungan **flash attention** (`ml.FlashAttentionSupported`).
- Format model **GGUF** dan **safetensors**.
- **Template prompt** untuk banyak keluarga model (alfred, alpaca, chatml, chatqa, codellama, command-r, falcon, gemma, granite, llama2, llama3, magicoder, mistral, openchat, phi-3, solar, starcoder2, vicuna, zephyr).
- **Output terstruktur** melalui grammar GBNF (`llm/gbnf.go`) dan `xgrammar`.
- **Thinking/reasoning** dengan parsing dan template (`thinking/`, `middleware/thinking.go`).
- **Tool calling** (`api/types.go`: `Tool`, `ToolCall`, `Tools`).
- **Multimodal**: gambar dan audio (`llm/media.go`).
- **Speech/transcription** (`server/speech.go`, `server/transcription.go`, `mlxrunner/speech.go`).
- **Cloud proxy** (`server/cloud_proxy.go`, `server/codex_proxy.go`).
- **Updater** aplikasi desktop (`app/updater/`).
- **UI desktop** berbasis React + Vite + TanStack Router (`app/ui/app/package.json`).
- **Tray Windows** (`app/wintray/`).
- **Metrics** (`api/metrics_test.go`, `middleware/metrics.go`).
- **Cache** model dan prefix (`server/model_caches.go`, `mlxrunner/prefix_cache.go`, `mlxrunner/cache_*`).

## Prasyarat

- **Go 1.26.11** (dari `go.mod`).
- **CMake** dan **Ninja** untuk build native penuh (`AGENTS.md`, `Dockerfile` menggunakan `CMAKE_GENERATOR=Ninja`).
- **CGO** diaktifkan untuk build Go dengan backend native (`Dockerfile`: `ENV CGO_ENABLED=1`).
- Untuk build GPU: toolkit CUDA, ROCm, atau Vulkan SDK sesuai target (terlihat pada stage Dockerfile).
- Untuk MLX: `BLAS_INCLUDE_DIRS` dan `LAPACK_INCLUDE_DIRS` (Dockerfile menggunakan `/usr/include/openblas`).

## Panduan Kontribusi

Dari `AGENTS.md`, alur build dan pengembangan dijelaskan secara singkat. Repositori juga menyertakan `CONTRIBUTING.md` dan `CLAUDE.md`, namun isi `CONTRIBUTING.md` **tidak disertakan** dalam materi sehingga detail pedomannya tidak dapat dipastikan dari kode sumber.

`CLAUDE.md` hanya menyatakan: "See `AGENTS.md` for the shared agent instructions for this repository."

## Keamanan

Dari `SECURITY.md`:

- Laporkan kerentanan melalui [GitHub advisories](https://github.com/ollama/ollama/security/advisories/new), bukan issue publik.
- Sertakan deskripsi kerentanan, langkah reproduksi, dampak, dan mitigasi.
- Praktik terbaik: rutin memperbarui Ollama, mengamankan akses ke instance hosted, dan memantau aktivitas tidak wajar.
- Kontak: `hello@ollama.com`.

## Lisensi

MIT License — Copyright (c) Ollama. Lihat file `LICENSE`.

## Kontak / Penulis

Dari `SECURITY.md`, kontak yang tercatat adalah `hello@ollama.com`. Informasi penulis lain **tidak dapat dipastikan dari kode sumber**.

## Badges

Tidak dapat dipastikan dari kode sumber — tidak ada badge atau URL CI yang tercantum dalam materi yang diberikan.

## Metadata Paket

- **Nama modul**: `github.com/ollama/ollama` (`go.mod`)
- **Bahasa**: Go (`go 1.26.11`)
- **Lisensi**: MIT
- **Dependensi langsung utama** (dari blok `require` non-indirect di `go.mod`):
  - `github.com/TheTitanrain/w32`
  - `github.com/containerd/console`
  - `github.com/gin-gonic/gin v1.12.0`
  - `github.com/google/go-cmp v0.7.0`
  - `github.com/google/uuid v1.6.0`
  - `github.com/ledongthuc/pdf`
  - `github.com/mattn/go-sqlite3 v1.14.52`
  - `github.com/olekukonko/tablewriter v0.0.5`
  - `github.com/spf13/cobra v1.7.0`
  - `github.com/stretchr/testify v1.12.1`
  - `github.com/x448/float16 v0.8.4`
  - `golang.org/x/sync v0.25.0`
  - `golang.org/x/sys v0.50.0`
  - `github.com/agnivade/levenshtein v1.1.1`
  - `github.com/charmbracelet/bubbletea v1.3.10`
  - `github.com/charmbracelet/lipgloss v1.1.0`
  - `github.com/charmbracelet/x/ansi v0.10.1`
  - `github.com/d4l3k/go-bfloat16`
  - `github.com/emirpasic/gods/v2`
  - `github.com/klauspost/compress v1.20.3`
  - `github.com/mattn/go-runewidth v0.0.16`
  - `github.com/pelletier/go-toml/v2 v2.4.3`
  - `github.com/pkg/browser`
  - `github.com/tkrajina/typescriptify-golang-structs v0.2.0`
  - `github.com/tree-sitter/go-tree-sitter v0.25.0`
  - `github.com/tree-sitter/tree-sitter-cpp v0.23.4`
  - `github.com/wk8/go-ordered-map/v2 v2.1.8`
  - `golang.org/x/image v0.47.0`
  - `golang.org/x/mod v0.42.0`
  - `github.com/gin-contrib/cors v1.7.9`
  - `golang.org/x/crypto v0.59.0`
  - `golang.org/x/term v0.48.0`
  - `golang.org/x/text v0.44.0`
  - `gopkg.in/yaml.v3 v3.0.1`

- **Frontend desktop** (`app/ui/app/package.json`): `app` versi `0.0.0`, private, tipe `module`. Dependensi utama mencakup `react ^19.1.0`, `@tanstack/react-query`, `@tanstack/react-router`, `@headlessui/react`, `@heroicons/react`, `framer-motion`, `katex`, `ollama ^0.6.0`, `streamdown`.

## Arsitektur

Struktur folder mencerminkan arsitektur berlapis:

- **Entry point**: `main.go` → `cmd.NewCLI()`.
- **CLI & TUI**: `cmd/` (termasuk `cmd/launch/`, `cmd/tui/`, `cmd/bench/`).
- **Server & API**: `server/` (rute, scheduler, create, download, speech, transcription, cloud proxy), `api/` (client + types), `middleware/` (OpenAI, Anthropic, metrics, thinking, web search).
- **Backend inferensi**: `llm/` (llama.cpp server, GBNF, media, scoring), `mlx/` (binding C ke MLX, ops, fast kernels, top-k, CUDA arch check), `mlxrunner/` (runner, cache, tokenizer, xgrammar, model architectures).
- **Model & format**: `fs/gguf/`, `fs/safetensors/`, `manifest/`, `create/`, `compatmigrate/`, `template/`, `thinking/`, `tools/`.
- **Perangkat & discovery**: `discover/` (GPU/CPU, CUDA/ROCm/Vulkan, native probe), `ml/` (device info, library path).
- **Aplikasi desktop**: `app/` (UI React di `app/ui/app/`, webview native, store SQLite via `mattn/go-sqlite3`, dialog, updater, wintray, server lokal).
- **Build & tooling**: `cmake/`, `llama/` (patch compat), `mlx/generator/` (generator binding C dari header via tree-sitter), `scripts/`, `Dockerfile`, `CMakeLists.txt`, `CMakePresets.json`.
- **Versi dependensi native**: `LLAMA_CPP_VERSION`, `MLX_VERSION` (`6a4891e5bc7e26dbe992a552eeffc9f0e397e5e3`), `MLX_C_VERSION`.

---

*Catatan: Informasi seperti isi `docs/development.md`, `CONTRIBUTING.md`, detail `scripts/install.sh`, dan signature lengkap `api/client.go` tidak dapat dipastikan dari materi kode sumber yang diberikan.*