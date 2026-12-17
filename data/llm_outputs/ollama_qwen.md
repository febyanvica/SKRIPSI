# Ollama

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Go](https://img.shields.io/badge/Go-1.26.11-00ADD8?logo=go)

## 1. Deskripsi Proyek
Ollama adalah platform open-source untuk menjalankan, membuat, dan mengelola model bahasa besar (LLM) secara lokal. Proyek ini mendukung berbagai arsitektur model modern (seperti Llama, Qwen, Gemma, DeepSeek, Nemotron, dll), akselerasi GPU multi-backend, serta menyediakan antarmuka CLI, Aplikasi Desktop, dan server API yang kompatibel dengan OpenAI dan Anthropic. Ollama memungkinkan pengguna untuk melakukan inferensi multimodal (teks, gambar, audio), menggunakan *tools*, *web search*, dan mode *thinking/reasoning* sepenuhnya secara lokal.

## 2. Fitur Utama
- **Inferensi LLM Lokal:** Dukungan multi-backend GPU (CUDA, ROCm, Vulkan, Metal, MLX) dan CPU.
- **Multimodal:** Dukungan untuk Vision (gambar) dan Audio/Speech (transkripsi & pemrosesan audio).
- **Thinking/Reasoning Models:** Dukungan native untuk model yang memiliki mode pikir/reasoning.
- **Tool Calling & Web Search:** Integrasi bawaan untuk pemanggilan *tools* dan pencarian web.
- **Format Model:** Mendukung impor dan pembuatan model dari format Safetensors dan GGUF.
- **Kompatibilitas API:** Middleware untuk kompatibilitas penuh dengan API OpenAI dan Anthropic.
- **Desktop App:** Aplikasi desktop dengan UI berbasis React/WebView, *system tray*, dan *auto-updater*.
- **Integrasi Pihak Ketiga:** Launcher bawaan untuk Claude Desktop, Codex, VSCode, Cline, OpenClaw, Hermes, dll.
- **Structured Output:** Dukungan untuk JSON mode dan *grammar-constrained generation* (GBNF).
- **Manajemen Cache:** *Prefix caching*, KV cache management, dan *speculative decoding*.

## 3. Prasyarat
- **Go:** Versi 1.26.11 (sesuai `go.mod`)
- **CMake:** Versi 3.31.2
- **Ninja:** Versi 1.12.1
- **Compiler:** C/C++ (GCC/Clang)
- **GPU Toolkit (Opsional untuk akselerasi hardware):**
  - NVIDIA CUDA: 12.8 atau 13.0
  - AMD ROCm: 7.2.1
  - Vulkan SDK: 1.4.321.1
  - NVIDIA JetPack: 6 (r36.4.0) untuk ARM64/Jetson
  - Apple Metal / MLX (untuk macOS)

## 4. Instalasi
### Build dari Sumber (Full Build)
```sh
cmake -B build .
cmake --build build --parallel 8
./ollama serve
```

### Quick Go-Only Iteration
```sh
go build .
go run . serve
```

### Docker
Repositori ini menyertakan `Dockerfile` multi-stage yang mendukung berbagai arsitektur dan backend GPU (CUDA, ROCm, Vulkan, MLX, JetPack).
```sh
docker build -t ollama .
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama
```

### Script Instalasi
Tersedia script instalasi dan build untuk berbagai platform di dalam folder `scripts/`:
- Linux/macOS: `scripts/install.sh`, `scripts/build_linux.sh`, `scripts/build_darwin.sh`
- Windows: `scripts/install.ps1`, `scripts/build_windows.ps1`

## 5. Cara Penggunaan
### Perintah CLI
Ollama menggunakan `spf13/cobra` untuk manajemen CLI. Beberapa perintah utama:
- `ollama serve` : Menjalankan server Ollama (default port 11434).
- `ollama create <nama_model>` : Membuat model dari `Modelfile` atau direktori Safetensors.
- `ollama launch <integrasi>` : Menghubungkan Ollama ke aplikasi pihak ketiga (contoh: `ollama launch claude`, `ollama launch codex`, `ollama launch cline`).

### API Endpoints
Server mengekspos REST API (termasuk *proxy* ke backend Ollama native):
- `GET /api/tags` : Daftar model yang tersedia.
- `POST /api/show` : Menampilkan informasi model.
- `GET /api/version` & `GET /api/status` : Status server.
- `POST /api/v1/create-chat` : Membuat sesi chat baru.
- `POST /api/v1/chat/{id}` : Mengirim pesan ke sesi chat (mendukung *streaming*, *tools*, dan *thinking*).
- `GET /api/v1/models/cloud` & `POST /api/v1/model/upstream` : Manajemen model cloud/upstream.

*(Catatan: Endpoint kompatibilitas OpenAI dan Anthropic juga tersedia melalui middleware).*

## 6. Arsitektur
Struktur folder mencerminkan pemisahan concern yang jelas:
- `cmd/`: Entry point CLI, TUI (Bubbletea), dan launcher untuk integrasi pihak ketiga.
- `server/`: HTTP server, routing, penjadwalan inferensi, dan manajemen model.
- `api/`: Klien Go dan definisi tipe data untuk API Ollama.
- `llm/` & `mlx/`: Mesin inferensi inti, penanganan GGUF/Safetensors, dan kernel GPU (CUDA, Metal, ROCm, Vulkan).
- `mlxrunner/`: Runner khusus MLX, manajemen cache, tokenizer, dan implementasi arsitektur model.
- `create/` & `manifest/`: Pipeline pembuatan model, kuantisasi, dan manajemen manifest.
- `app/`: Aplikasi desktop (UI React, updater, system tray, webview, local store).
- `middleware/`: Layer translasi untuk kompatibilitas API OpenAI & Anthropic.
- `model/`: Parser dan renderer template chat untuk berbagai arsitektur model (Qwen, Llama, Gemma, DeepSeek, dll).
- `template/`: Kumpulan template chat (Go templates).

## 7. Metadata Paket
- **Module:** `github.com/ollama/ollama`
- **Go Version:** `1.26.11`
- **Dependensi Utama:**
  - `github.com/gin-gonic/gin` (HTTP Web Framework)
  - `github.com/spf13/cobra` (CLI)
  - `github.com/mattn/go-sqlite3` (Local database/store)
  - `github.com/charmbracelet/bubbletea` & `lipgloss` (TUI)
  - `github.com/google/uuid`
  - `github.com/x448/float16` & `github.com/d4l3k/go-bfloat16` (Presisi numerik ML)
  - `github.com/ledongthuc/pdf` (Parsing dokumen PDF)
  - `github.com/tree-sitter/go-tree-sitter` (Parsing kode untuk generator MLX)
  - `github.com/quic-go/quic-go` (Networking)

## 8. Panduan Kontribusi
Untuk instruksi pengembangan, prasyarat platform, dan alur kerja lengkap, silakan merujuk ke file `AGENTS.md` dan `docs/development.md` di dalam repositori.
- **Build cepat:** Gunakan `go build .` untuk iterasi Go-only.
- **Full build:** Gunakan `cmake` untuk mengompilasi backend native dan GPU kernels.

## 9. Lisensi
Proyek ini dilisensikan di bawah **MIT License**.
Copyright (c) Ollama. Lihat file `LICENSE` untuk detail lengkap.

## 10. Kontak / Penulis
- **Organisasi:** Ollama
- **Website:** [https://ollama.com](https://ollama.com)
- **Email Kontak (Keamanan & Umum):** hello@ollama.com
- **Pelaporan Kerentanan:** Silakan buat laporan melalui [Github Advisories](https://github.com/ollama/ollama/security/advisories/new). Jangan membuka *public issue* untuk masalah keamanan.