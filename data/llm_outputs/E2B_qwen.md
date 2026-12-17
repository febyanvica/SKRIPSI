# E2B

E2B adalah platform yang menyediakan lingkungan cloud yang aman dan terisolasi (sandbox) untuk agen AI. Repositori ini merupakan monorepo yang berisi SDK (JavaScript/TypeScript dan Python), antarmuka baris perintah (CLI), serta berbagai paket utilitas dan ekstensi seperti Code Interpreter, Desktop Sandbox, dan dukungan Agent Client Protocol (ACP).

## Fitur Utama

- **Cloud Sandboxes**: Lingkungan Linux yang aman dan terisolasi untuk menjalankan kode, mengelola sistem file, menjalankan perintah, dan mengakses internet.
- **Code Interpreter**: Eksekusi kode stateful di dalam sandbox.
- **Desktop Sandbox**: Lingkungan cloud dengan antarmuka mirip desktop, siap digunakan untuk *AI Computer Use*.
- **Agent Client Protocol (ACP)**: Dukungan native untuk menjalankan agen ACP di dalam sandbox E2B.
- **Dockerfile Utils**: Parser Dockerfile, shell lexer, dan pencocok pola `.dockerignore` yang di-port dari BuildKit dan Moby.
- **Manajemen Volume**: Dukungan untuk membuat, menghubungkan, dan mengelola volume penyimpanan.
- **CLI Lengkap**: Alat baris perintah untuk mengelola template sandbox, sandbox, proyek, workspace, dan autentikasi.

## Arsitektur Repositori

Repositori ini diatur sebagai monorepo menggunakan `pnpm` workspace. Struktur utamanya adalah:

```text
├── packages
│   ├── js-sdk                 # SDK JavaScript/TypeScript inti (e2b)
│   ├── python-sdk             # SDK Python inti (e2b)
│   ├── cli                    # Antarmuka baris perintah (@e2b/cli)
│   ├── code-interpreter-js    # Paket Code Interpreter untuk JS/TS
│   ├── code-interpreter-python# Paket Code Interpreter untuk Python
│   ├── desktop-js             # Paket Desktop Sandbox untuk JS/TS
│   ├── desktop-python         # Paket Desktop Sandbox untuk Python
│   ├── acp-js                 # Integrasi Agent Client Protocol untuk JS/TS
│   ├── acp-python             # Integrasi Agent Client Protocol untuk Python
│   ├── dockerfile-utils-js    # Utilitas parsing Dockerfile untuk JS/TS
│   └── dockerfile-utils-python# Utilitas parsing Dockerfile untuk Python
├── scripts                    # Skrip utilitas (misalnya fetch-spec.sh)
├── skills                     # Definisi skill (misalnya stripe-projects, tdd)
├── templates                  # Template Docker (misalnya httpbin)
├── .changeset                 # Konfigurasi dan catatan perubahan versi
└── package.json               # Konfigurasi root monorepo
```

## Prasyarat

Berdasarkan metadata paket, lingkungan pengembangan memerlukan:
- **Node.js**: >= 22.19.0
- **Python**: >= 3.11
- **Package Manager**: `pnpm` >= 10.16.0 < 11 (versi yang dikunci: 10.34.5)
- **Python Tooling**: `uv` (digunakan untuk manajemen dependensi dan build paket Python)

## Instalasi

1. Clone repositori ini.
2. Instal dependensi JavaScript/TypeScript menggunakan `pnpm`:
   ```bash
   pnpm install
   ```
3. Untuk paket Python, pastikan `uv` terinstal dan jalankan perintah sinkronisasi/lock di dalam direktori paket Python yang bersangkutan (misalnya `packages/python-sdk`):
   ```bash
   cd packages/python-sdk
   uv sync
   ```

## Cara Penggunaan

### 1. Command Line Interface (CLI)
CLI menyediakan perintah untuk mengelola sumber daya E2B. Binari tersedia sebagai `e2b`.

Contoh perintah utama:
```bash
# Autentikasi
e2b auth login

# Manajemen Proyek
e2b project list
e2b project use <project>

# Manajemen Workspace
e2b workspace list

# Manajemen Template Sandbox
e2b template init
e2b template create
e2b template list

# Manajemen Sandbox
e2b sandbox create
e2b sandbox list
e2b sandbox connect <sandbox-id>
e2b sandbox kill <sandbox-id>
```

### 2. JavaScript / TypeScript SDK
Instal paket inti:
```bash
pnpm add e2b
```

Contoh penggunaan dasar:
```typescript
import { Sandbox } from 'e2b'

// Membuat sandbox baru dari template default
const sandbox = await Sandbox.create()

// Menjalankan perintah di dalam sandbox
const result = await sandbox.commands.run('python3 --version')
console.log(result.stdout)

// Mengakhiri sandbox
await sandbox.kill()
```

### 3. Python SDK
Instal paket inti menggunakan `uv` atau `pip`:
```bash
uv add e2b
```

Contoh penggunaan dasar:
```python
from e2b import Sandbox

# Membuat sandbox baru dari template default
sandbox = Sandbox.create()

# Menjalankan perintah di dalam sandbox
result = sandbox.commands.run("python3 --version")
print(result.stdout)

# Mengakhiri sandbox
sandbox.kill()
```

## Panduan Kontribusi

Repositori ini menyertakan file `CONTRIBUTING.md` dan `CODEOWNERS`. Skrip pengembangan utama yang tersedia di root `package.json` meliputi:

- `pnpm run build`: Membangun paket (dimulai dari `js-sdk`).
- `pnpm run test`: Menjalankan suite pengujian secara rekursif.
- `pnpm run lint`: Menjalankan `oxlint` untuk pemeriksaan kode.
- `pnpm run format`: Memformat kode menggunakan `prettier`.
- `pnpm run typecheck`: Memeriksa tipe TypeScript.
- `pnpm run changeset`: Mengelola perubahan versi dan changelog.

Untuk pengembangan paket Python, gunakan perintah `make` yang tersedia di masing-masing direktori paket (misalnya `make typecheck`, `make lint`, `make format`) yang dibungkus oleh `uv run`.

## Metadata Paket

| Nama Paket | Versi | Lisensi | Deskripsi Singkat |
|------------|-------|---------|-------------------|
| `e2b` (js-sdk) | 2.67.1 | MIT | SDK inti untuk memberikan lingkungan cloud kepada agen. |
| `e2b` (python-sdk) | 2.67.1 | MIT | SDK Python inti untuk lingkungan cloud. |
| `@e2b/cli` | 2.26.1 | MIT | CLI untuk mengelola template dan sandbox E2B. |
| `@e2b/code-interpreter` | 2.9.1 | MIT | Eksekusi kode stateful (JS/TS). |
| `@e2b/code-interpreter-python` | 2.11.14 | Tidak dapat dipastikan dari kode sumber (mengikuti induk) | Eksekusi kode stateful (Python). |
| `@e2b/desktop` | 2.5.0 | MIT | Sandbox desktop di cloud untuk AI Computer Use (JS/TS). |
| `@e2b/desktop-python` | 2.7.2 | MIT | Sandbox desktop di cloud untuk AI Computer Use (Python). |
| `@e2b/acp` | 0.1.1 | Apache-2.0 | Menjalankan agen Agent Client Protocol di sandbox (JS/TS). |
| `@e2b/acp-python` | 0.1.3 | Apache-2.0 | Menjalankan agen Agent Client Protocol di sandbox (Python). |
| `@e2b/dockerfile-utils` | 0.1.2 | Apache-2.0 | Parser Dockerfile dan utilitas terkait (JS/TS). |
| `@e2b/dockerfile-utils-python`| 0.1.2 | Tidak dapat dipastikan dari kode sumber (mengikuti induk) | Parser Dockerfile dan utilitas terkait (Python). |

## Lisensi

Sebagian besar paket dalam repositori ini (termasuk SDK inti, CLI, dan Desktop) dilisensikan di bawah **Lisensi MIT**. Beberapa paket utilitas dan protokol (seperti `acp` dan `dockerfile-utils`) dilisensikan di bawah **Lisensi Apache-2.0**. Lihat file `LICENSE` di root repositori atau di dalam masing-masing direktori paket untuk detail lengkapnya.

## Kontak / Penulis

- **Penulis**: FoundryLabs, Inc.
- **Email**: hello@e2b.dev
- **Situs Web**: [https://e2b.dev](https://e2b.dev)
- **Pelacakan Bug**: [https://github.com/e2b-dev/e2b/issues](https://github.com/e2b-dev/e2b/issues)