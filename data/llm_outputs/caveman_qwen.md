# Caveman

**Caveman** adalah toolkit kompresi konteks, proxy lokal, dan manajemen memori yang dapat dipulihkan (*recoverable*) untuk agen coding AI. Caveman membungkus agen seperti Claude Code, Codex, Gemini CLI, OpenCode, Pi, Aider, dan lainnya untuk mengurangi penggunaan token secara signifikan, mencatat penghematan, serta menyediakan alat browser dan server MCP bawaan.

Seluruh perhitungan penghematan token bersifat lokal dan berbasis inferensi (*inferred-only*), dengan jaminan keamanan byte (*byte-safe*) melalui mekanisme Caveman Context Recovery (CCR).

## Arsitektur

Proyek ini adalah monorepo yang menggabungkan **Go** (untuk mesin kompresi berkinerja tinggi, proxy, MCP, memori, dan driver browser) dan **Node.js/TypeScript** (untuk CLI, installer, SDK, dan ekstensi browser).

*   **Local Proxy**: Proxy byte-safe lokal (`127.0.0.1:8787`) yang menyadap lalu lintas agen, melakukan kompresi, dan mencatat pengeluaran.
*   **CCR (Caveman Context Recovery)**: Penyimpanan SQLite lokal yang memetakan konten yang dikompresi kembali ke aslinya secara byte-exact.
*   **MCP & Code-Mode**: Server MCP bawaan yang mengekspos alat kompresi, pengambilan (retrieval), dan eksekusi pipeline MCP.
*   **Multi-Harness**: Mendeteksi dan mengonfigurasi agen coding secara otomatis melalui profil dan hook bawaan.

## Prasyarat

*   **Node.js**: `>= 22.13` (untuk CLI) atau `>= 18` (untuk installer dasar).
*   **Go**: `1.26.11` (jika membangun binary mesin/proxy dari sumber).
*   **Agen Coding**: Claude Code, Codex, Gemini CLI, OpenCode, Pi, Aider, Hermes, OpenClaw, Kilo, atau Qwen.

## Instalasi

### 1. Melalui Installer NPM (Direkomendasikan)
Installer akan mendeteksi agen coding yang terpasang di sistem Anda dan mengonfigurasinya secara otomatis:
```bash
npx caveman-install
# atau instal secara global
npm install -g caveman-installer
caveman-install
```

### 2. Melalui CLI Caveman
Untuk menginstal CLI utama secara manual:
```bash
npm install -g @caveman-ai/cli
```

### 3. Melalui Docker (Untuk Proxy Standalone)
Untuk menjalankan proxy sebagai layanan (misalnya di VPC atau server bersama):
```bash
cd deploy
# Buat file .env dan isi CAVEMAN_AUTH_TOKEN
echo "CAVEMAN_AUTH_TOKEN=$(openssl rand -hex 32)" > .env
docker compose up -d
```

## Cara Penggunaan

### Setup dan Wrapping Agen
Jalankan setup untuk memastikan binary Go terpasang dan agen terdeteksi:
```bash
caveman setup
```

Bungkus agen coding Anda agar lalu lintasnya diarahkan melalui proxy lokal Caveman:
```bash
caveman wrap claude
caveman wrap codex
caveman wrap gemini
caveman wrap opencode
caveman wrap pi
```

### Memulai Proxy Lokal
Proxy lokal akan dijalankan secara otomatis oleh hook agen, tetapi Anda dapat memulainya secara manual:
```bash
caveman start
```

### Perintah CLI Utama
CLI Caveman (`caveman` atau `cave`) dibagi menjadi beberapa grup perintah:

**Think (Kompresi & Konversi)**
*   `caveman compress` : Kompres stdin; gunakan `compress catalog` untuk skema alat.
*   `caveman shrink` : Jalankan perintah dan jaga output agar dapat dipulihkan.
*   `caveman toon` : Konversi JSON ke atau dari format TOON yang kompak.

**Remember (Memori & Pemulihan)**
*   `caveman mem` : Siman, ingat kembali, atau lupakan konteks yang tahan lama.
*   `caveman retrieve` : Pulihkan konten yang dikompresi secara byte-exact.

**Execute (Alat & Ekstensi)**
*   `caveman mcp` : Tambah atau hapus alat pemulihan agen.
*   `caveman hooks` : Instal atau hapus hook agen.
*   `caveman browse` : Jelajahi web melalui alat browser yang dikompresi.
*   `caveman skills` : Instal skill agen.

**Inspect & Cloud**
*   `caveman status` : Lihat status runtime, agen yang terbungkus, dan penghematan.
*   `caveman doctor` : Diagnosis masalah konfigurasi agen atau proxy.
*   `caveman login` : Masuk ke Caveman Cloud (opsional, untuk routing dan analitik).

### Binary Go Mandiri
Selain CLI Node.js, Caveman menyediakan binary Go untuk tugas spesifik:
*   `caveman-engine` : Mesin kompresi mandiri (subperintah: `compress`, `detect`, `retrieve`, `stats`, `toon`, `pixel`, `evals`).
*   `caveman-proxy` : Server proxy byte-safe (subperintah: `serve`, `stats`, `trial`, `usage`, `learn`).
*   `caveman-mcp` : Server MCP over stdio (mendukung mode `codemode` dan `tools`).
*   `caveman-browse` : Driver browser CDP untuk snapshot, act, eval, dan recover.
*   `caveman-shrink` : Kompres katalog alat MCP/OpenAI.
*   `cavemem` : Server dan CLI untuk memori agen yang tahan lama (subperintah: `remember`, `recall`, `supersede`, `history`, `forget`).

**Contoh Penggunaan `cavemem`:**
```bash
cavemem remember "Preferensi pengguna: gunakan TypeScript strict mode."
cavemem recall "Preferensi TypeScript"
```

## Fitur Utama

*   **Recoverable Context Compression**: Mengompres konteks besar menjadi token yang lebih kecil dengan jaminan pemulihan byte-exact melalui handle CCR.
*   **Local Byte-Safe Proxy**: Proxy lokal tanpa dependensi cloud yang merekam pengeluaran dan menghitung penghematan token secara inferensial.
*   **Durable Agent Memory (`cavemem`)**: Memori agen berbasis BM25 dengan dukungan *supersede* dan *history*.
*   **Browser Automation (`caveman-browse`)**: Snapshot aksesibilitas yang dikompresi, tindakan berbasis UID, dan evaluasi JS melalui CDP.
*   **MCP Server & Code-Mode**: Ekspos alat mesin Caveman ke agen apa pun yang mendukung MCP, termasuk sandbox QuickJS untuk pipeline MCP.
*   **Tool Catalog Shrinking**: Mengompres definisi alat (tool schemas) tanpa menghilangkan token seleksi.
*   **Pixel Rendering**: Mengonversi teks/daftar menjadi gambar padat (PNG) untuk model yang mendukung visi, menghemat token teks.
*   **Multi-Agent Support**: Profil bawaan untuk Claude, Codex, Gemini, OpenCode, Pi, Aider, Hermes, OpenClaw, Kilo, dan Qwen.
*   **SDK & Integrasi**: SDK TypeScript dan Python untuk tracing gateway, penundaan alat, dan *checkpoints*.

## Metadata Paket

| Paket | Versi | Deskripsi |
| :--- | :--- | :--- |
| `caveman-installer` | 5.1.0 | Installer root yang mendeteksi dan mengonfigurasi agen. |
| `@caveman-ai/cli` | 5.1.0 | CLI utama untuk membungkus agen dan mengontrol proxy. |
| `@caveman-ai/sdk` | 1.2.0 | SDK TypeScript zero-dependency untuk gateway tracing. |
| `caveman-sdk` (PyPI) | 1.2.0 | SDK Python stdlib-only untuk gateway tracing. |
| `caveman-mcp` | 2.0.0 | Server MCP untuk alat kompresi/pemulihan over stdio. |
| `caveman-browse` | 2.0.0 | Driver browser CDP dengan snapshot terkompresi. |
| `caveman-shrink` | 2.0.0 | Alat untuk mengompres katalog alat MCP/OpenAI. |
| `cavemem` | 1.0.0 | Klien tipis dan server untuk memori agen yang tahan lama. |
| `@caveman-ai/device-auth`| 0.1.0 | Klien otorisasi perangkat bersama untuk alur login. |
| `@caveman-ai/pi` | 0.4.0 | Ekstensi native Caveman untuk agen coding Pi. |

## Panduan Kontribusi

Kontribusi sangat diterima! Silakan merujuk ke dokumen berikut yang tersedia di repositori untuk panduan spesifik:
*   `CONTRIBUTING.md` - Pedoman kontribusi umum.
*   `AGENTS.md` & `CLAUDE.md` - Pedoman dan konteks untuk agen AI yang membantu pengembangan repositori ini.
*   `CODE_OF_CONDUCT.md` - Standar perilaku komunitas.
*   `SECURITY.md` - Cara melaporkan kerentanan keamanan.

Untuk pengujian lokal pada CLI:
```bash
npm run test
# Atau pengujian cepat tanpa build penuh
npm run test:fast
```

## Lisensi & Kontak

*   **Lisensi Utama**: [Apache-2.0](./LICENSE)
*   **Penulis**: Julius Brussee
*   **Repositori**: [github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
*   **Masalah (Issues)**: [github.com/JuliusBrussee/caveman/issues](https://github.com/JuliusBrussee/caveman/issues)
*   **Beranda**: [https://getcaveman.dev](https://getcaveman.dev)

*(Catatan: Beberapa komponen binary dan peluncur mungkin memiliki lisensi tambahan seperti yang tertera pada `BINARY_LICENSE.md` dan `LICENSE.launcher` di masing-masing direktori paket).*